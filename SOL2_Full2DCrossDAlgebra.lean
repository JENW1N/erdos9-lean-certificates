import Mathlib

namespace SOL2Full2DCrossDAlgebra

theorem square_split (s x : ℤ) :
    (s + x) ^ 2 = s ^ 2 + x ^ 2 + 2 * s * x := by
  ring

theorem centered_cross_decomposition
    (R E Ess Exx Emix N Ns Nx : ℤ)
    (hE : E = Ess + Exx + Emix)
    (hN : N = Ns + Nx) :
    R * E - N ^ 2 =
      (R * Ess - Ns ^ 2) +
      (R * Exx - Nx ^ 2) +
      (R * Emix - 2 * Ns * Nx) := by
  rw [hE, hN]
  ring

theorem centered_same_d_decomposition
    (R Ess Ewithin Ebetween Ns massSquare : ℤ)
    (hE : Ess = Ewithin + Ebetween) :
    R * Ess - Ns ^ 2 =
      (R * Ewithin - massSquare) +
      (R * Ebetween - (Ns ^ 2 - massSquare)) := by
  rw [hE]
  ring

theorem constant_histogram_centered_zero
    (R c N E : ℤ)
    (hN : N = R * c)
    (hE : E = R * c ^ 2) :
    R * E - N ^ 2 = 0 := by
  rw [hN, hE]
  ring

theorem balanced_edge_count_F128 :
    2 * (8192 : ℤ) = 128 * 128 := by
  norm_num

theorem balanced_same_count_r4_F128 :
    (128 : ℤ) * (128 ^ 2 - 4) / 6 = 349440 := by
  norm_num

theorem ell_one_same_count_r4_F128 :
    (2 : ℤ) ^ 2 * 64 * (64 ^ 2 - 1) / 6 = 174720 := by
  norm_num

theorem ell_two_same_count_r4_F128 :
    (4 : ℤ) ^ 2 * 32 * (32 ^ 2 - 1) / 6 = 87296 := by
  norm_num

theorem r4_mass_split_F128 :
    (4194304 : ℤ) = 349440 + 3844864 := by
  norm_num

theorem r4_energy_split_F128 :
    (2167618592 : ℤ) = 16169184 + 1823842160 + 327607248 := by
  norm_num

theorem r4_same_fourth_split_F128 :
    (16169184 : ℤ) = 546872 + 15622312 := by
  norm_num

theorem r3_centered_numerator_F128 :
    (8192 : ℤ) * 8628761792 - 8388608 ^ 2 = 318072422400 := by
  norm_num

theorem r3_centered_numerator_F256 :
    (32768 : ℤ) * 550402384976 - 134217728 ^ 2 =
      21186841411584 := by
  norm_num

theorem r3_centered_energy_F256 :
    (21186841411584 : ℤ) / 32768 = 646571088 := by
  norm_num

end SOL2Full2DCrossDAlgebra
