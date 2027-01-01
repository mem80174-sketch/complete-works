#!/usr/bin/env python3
"""Unit tests for Part IV simulation (MYSTERIUM-BUNDLE-10)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import sim_part4 as s

def run_tests():
    b1 = s.bench_sandwiched_sub1()
    assert b1["part4_sandwiched_sub1_holdgate"]["holdgate_flushed_sum_drift"] < 1e-10
    assert b1["part4_sandwiched_sub1_holdgate"]["hardware_divisions_used"] == 0
    assert b1["part4_sandwiched_sub1_holdgate"]["energy_savings_vs_wide_promote_pct"] > 70.0
    assert b1["part4_sandwiched_sub1_holdgate"]["mean_lateral_hop_sandwiched"] == 1.0
    assert b1["part4_sandwiched_sub1_holdgate"]["mae_reduction_vs_coarse_fast_x"] > 1000.0

    b2 = s.bench_inroad_vs_tollbooth()
    assert b2["inroad_sensor_total_cycles"] < b2["tollbooth_total_cycles"]
    assert b2["speedup_x"] > 2.0

    b3 = s.bench_inverse_path_balancing()
    assert b3["arrival_skew_reduction_pct"] > 60.0
    assert b3["total_wire_energy_reduction_pct"] > 65.0

    b4 = s.bench_collatz_chunked_folding()
    assert b4["exact_roundtrip_8bit_table"] == f"{b4['total_integer_vectors']}/{b4['total_integer_vectors']}"
    assert b4["exact_roundtrip_16bit_table"] == f"{b4['total_integer_vectors']}/{b4['total_integer_vectors']}"
    assert b4["sub1_fraction_exact_roundtrip"] == "200/200"
    assert b4["roundtrip_max_error"] == 0.0
    print("ALL 13 PART-IV SIMULATION ASSERTIONS PASSED.")

if __name__ == "__main__":
    run_tests()
