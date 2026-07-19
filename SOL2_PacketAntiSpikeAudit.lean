import Mathlib

namespace SOL2PacketAntiSpikeAudit

/-! Exact rational-exponent checks for the packet anti-spike argument. -/

theorem one_A_diagonal_exponent :
    (2 : ℚ) - 1 / 5 = 9 / 5 := by
  norm_num

theorem one_A_completion_exponent :
    (1 : ℚ) + (12 / 5 - 4 / 5) / 2 = 9 / 5 := by
  norm_num

theorem one_A_character_sum_exponent :
    (9 : ℚ) / 5 / 2 = 9 / 10 := by
  norm_num

theorem one_A_packet_saving :
    (2 : ℚ) - 9 / 5 = 1 / 5 := by
  norm_num

theorem two_A_outer_spacing :
    (1 : ℚ) - 8 / 35 = 27 / 35 := by
  norm_num

theorem two_A_inner_spacing :
    (1 : ℚ) - 16 / 35 = 19 / 35 := by
  norm_num

theorem two_A_own_conductor :
    (12 : ℚ) / 5 - 27 / 35 - 19 / 35 = 38 / 35 := by
  norm_num

theorem two_A_inner_balance_left :
    (2 : ℚ) - 16 / 35 = 54 / 35 := by
  norm_num

theorem two_A_inner_balance_right :
    (1 : ℚ) + (38 / 35) / 2 = 54 / 35 := by
  norm_num

theorem two_A_correlation_exponent :
    (54 : ℚ) / 35 / 2 = 27 / 35 := by
  norm_num

theorem two_A_outer_balance_left :
    (2 : ℚ) - 8 / 35 = 62 / 35 := by
  norm_num

theorem two_A_outer_balance_right :
    (1 : ℚ) + 27 / 35 = 62 / 35 := by
  norm_num

theorem two_A_character_sum_exponent :
    (62 : ℚ) / 35 / 2 = 31 / 35 := by
  norm_num

theorem two_A_trivial_saving :
    (1 : ℚ) - 31 / 35 = 4 / 35 := by
  norm_num

theorem two_A_packet_saving :
    (2 : ℚ) - 62 / 35 = 8 / 35 := by
  norm_num

theorem two_A_sixth_moment_exponent :
    (2 : ℚ) + 62 / 35 = 132 / 35 := by
  norm_num

theorem two_A_target_exponent :
    (17 : ℚ) / 5 = 119 / 35 := by
  norm_num

theorem two_A_target_gap :
    (132 : ℚ) / 35 - 17 / 5 = 13 / 35 := by
  norm_num

theorem third_A_is_inferior :
    (137 : ℚ) / 150 - 31 / 35 = 29 / 1050 := by
  norm_num

theorem two_A_general_power_exponent (β : ℚ) :
    1 + (β + 3) / 7 = (β + 10) / 7 := by
  ring

theorem tightened_scale_two_A_gap (β : ℚ) :
    2 + (β + 10) / 7 - (6 - β) = (8 * β - 18) / 7 := by
  ring

theorem tightened_scale_boundary_gap :
    ((8 : ℚ) * (13 / 5) - 18) / 7 = 2 / 5 := by
  norm_num

end SOL2PacketAntiSpikeAudit
