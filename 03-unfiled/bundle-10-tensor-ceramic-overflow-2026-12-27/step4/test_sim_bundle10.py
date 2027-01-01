#!/usr/bin/env python3
"""Unit tests verifying all MYSTERIUM-BUNDLE-10 simulations (honest physics,
conservation bounds, non-negative metrics, and scenario monotonicity)."""
import json, os, sys
sys.path.insert(0, "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/step4")
import sim_bundle10 as s

def run_tests():
    # 1. Early-exit HoldGate exact conservation vs quantized inputs
    r1 = s.sim_part1_early_exit_holdgate()
    for d in ["depth_16", "depth_32", "depth_48", "depth_64"]:
        assert r1["middle_4bit_early_exit_holdgate"][d]["mae_vs_quant_exact"] < 1e-8, f"4-bit flush failed at {d}"
        assert r1["best_8bit_early_exit_holdgate"][d]["mae_vs_quant_exact"] < 1e-8, f"8-bit flush failed at {d}"
        assert r1["best_8bit_early_exit_holdgate"][d]["mae_vs_fp64"] < r1["middle_4bit_early_exit_holdgate"][d]["mae_vs_fp64"], f"8-bit should beat 4-bit at {d}"
        assert r1["middle_4bit_early_exit_holdgate"][d]["mae_vs_fp64"] < r1["worst_4bit_static_no_boost"][d]["mae_vs_fp64"], f"HoldGate should beat static no-boost at {d}"

    # 2. 3D Cube topology strictly reduces mean hops vs flat 2D grid
    r2 = s.sim_part1_3d_cube_topology()
    assert r2["best_cubic_3d_14x14x14"]["diameter_hops"] <= r2["middle_balanced_3d_16x16x10"]["diameter_hops"] < r2["worst_elongated_3d_8x64x5"]["diameter_hops"] < r2["baseline_2d_flat_51x51x1"]["diameter_hops"]
    assert r2["middle_balanced_3d_16x16x10"]["mean_hops"] < r2["worst_elongated_3d_8x64x5"]["mean_hops"] < r2["baseline_2d_flat_51x51x1"]["mean_hops"]
    assert r2["best_cubic_3d_14x14x14"]["mean_hops"] < r2["worst_elongated_3d_8x64x5"]["mean_hops"]

    # 3. Optical-silicon-edge latency ordering
    r3 = s.sim_part1_optical_silicon_edge()
    assert r3["best_monolithic_bonded_edge"]["total_gate_cycle_ps"] < r3["middle_co_packaged_silicon_edge"]["total_gate_cycle_ps"] < r3["worst_high_oeo_penalty"]["total_gate_cycle_ps"]

    # 4. Ceramic-hex sandwich physics & buoyancy
    r4 = s.sim_part2_ceramic_hex_sandwich()
    for k, v in r4.items():
        assert 10.0 < v["areal_mass_kg_m2"] < 47.1, f"{k} mass out of range"
        assert v["min_bend_radius_m"] > 0.1 and v["min_bend_radius_m"] < 3.0, f"{k} bend radius unrealistic"
        assert v["thermal_R_m2K_W"] > 0.1
    assert r4["TierC_Opt2_EGlass_Marine"]["buoyant_in_seawater"] is True
    assert r4["TierM_Opt1_Al5083_TubeFoam"]["buoyant_in_seawater"] is True

    # 5. Overflow lane saves static power vs wide AND cuts drops/queue vs narrow
    r5 = s.sim_part3_overflow_lane()
    for scen, d in r5.items():
        assert d["power_gated_overflow"]["static_power_saved_vs_wide_pct"] > 5.0, f"{scen} no power savings"
        assert d["power_gated_overflow"]["p99_queue"] <= d["narrow_no_overflow"]["p99_queue"], f"{scen} p99 not improved"
        assert d["power_gated_overflow"]["dropped_ops"] <= d["narrow_no_overflow"]["dropped_ops"], f"{scen} drops not improved"

    print("ALL 15 BUNDLE-10 SIMULATION ASSERTIONS PASSED (100%).")

if __name__ == "__main__":
    run_tests()
