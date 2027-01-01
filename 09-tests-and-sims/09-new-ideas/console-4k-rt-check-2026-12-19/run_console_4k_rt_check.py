#!/usr/bin/env python3
"""Console native-4K heavy ray tracing check (Dec 19, 2026).

Tests the already-filed stack on true native 4K (3840x2160) with heavy ray
tracing and zero upscaling, against the Dec 14, 2026 baseline.
Internal engineering model only. Nothing filed, signed, paid, sent or published.
All outputs are first-order models, not bench data.
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = ["worst", "normal", "best"]

# ---------------------------------------------------------------- Dec 14 baseline inputs
# Source: /workspace/rev6-prov/staged_specs/compute_screen_match.py (Dec 14, 2026, ADDENDUM 2)
HEAT = [424.2684242963898, 428.5325974997253, 432.19090202099335]   # [MODELED] W heat removed
CPU = [88.0, 65.0, 65.0]        # [PUBLISHED] Ryzen 7 9700X PPT worst / TDP
BOARD = [25.0, 20.0, 15.0]      # [ASSUMED]
MEM = [10.0, 8.0, 6.0]          # [ASSUMED] 32 GB DDR5
STOR = [11.0, 8.0, 5.0]         # [ASSUMED]
FANS = [12.0, 9.0, 6.0]         # [ASSUMED]
DCDC = [0.05, 0.04, 0.03]       # [ASSUMED] conversion loss share
RANGE = 0.80                    # cubic-law validity floor used on Dec 14
# (name, board W, FP32 TFLOPS, raster 4K fps, RT 4K fps) [PUBLISHED]
GPUS = {
    "RTX 5070 Ti": (300.0, 43.94, 68.6, 36.7),
    "RX 9070 XT": (304.0, 48.66, 65.8, 30.1),
    "RTX 5080": (360.0, 56.28, 77.4, 42.1),
    "RTX 5090": (575.0, 104.8, 110.8, 64.1),
}
BASE_EXPECT = {
    "gpu_w": [258.0651659965617, 302.0505745189666, 322.60281749611005],
    "raster": [65.241933974763, 73.00176310610816, 74.62130601874642],
    "rt": [34.903483627898, 39.70767734841284, 40.58859151665664],
    "p60_5090": 471.57145351090867,
    "shortfall": 148.96863601479862,
}

def other_load(i):
    return CPU[i] + BOARD[i] + MEM[i] + STOR[i] + FANS[i]

def gpu_budget(i, heat, extra_internal_w=0.0):
    return heat / (1 + DCDC[i]) - other_load(i) - extra_internal_w

def clock_ratio(P, board):
    return 1.0 if P >= board else (P / board) ** (1.0 / 3.0)

def choose(i, P):
    """Dec 14 rule: best in-range native 4K raster fps (cap >= 0.80 x board)."""
    best = None
    for n, (bw, tf, rs, rt) in GPUS.items():
        if n == "RX 9070 XT" and False:
            continue
        if P >= RANGE * bw:
            c = clock_ratio(P, bw)
            if best is None or rs * c > best[1]:
                best = (n, rs * c, rt * c, c, bw)
    return best

# ---------------------------------------------------------------- upgrade inputs
# Syldrun + 4-mode memory feed utilization (SIM-HYB-17, Dec 17): baseline util 0.52,
# raw 0.72/0.84/0.945, minus tamper+key-check 4.5/2.8/1.5 %. [MODELED]
U_BASE = 0.52
U17 = [0.720 * (1 - 0.045), 0.840 * (1 - 0.028), 0.945 * (1 - 0.015)]
# Syldrun legacy-to-native kernel throughput after DMZ staging+wipe (SIM-HYB-18A). [MODELED]
S18A = [1.1392, 1.4985000000000002, 1.9482]
# Potting + key-erase thermal resistance penalty (SIM-HYB-03). [MODELED]
POT = [0.06, 0.04, 0.03]
# Share of heavy-RT frame time that is memory / BVH-traversal bound. [ASSUMED] sweep.
F_MEM = [0.30, 0.50, 0.70]
F_CENTRAL = 0.50
# Tier 3 PN-3 liquid block: Dec 12 max-ceiling loop 5.4 says the exhaust-air limit still
# sets sustained watts. Upper bound: 200 mm axial, dense radiator core, clogged. [MODELED]
LIQ_HEAT_UPPER = [464.9, 464.9, 464.9]
PUMP_W = [6.0, 4.0, 2.0]         # [ASSUMED] liquid pump electrical draw inside the box
# OCuLink tandem.
OCULINK_GBPS = 63.015            # [DERIVED] PCIe 4.0 x4 usable after 128b/130b
FRAME_4K120_GBPS = 23.888        # [DERIVED] uncompressed 4K120 8-bit
MG_EFF = [0.70, 0.80, 0.90]      # [ASSUMED] multi-GPU scaling efficiency of added GPU
EXT_GPU = ["RTX 5070 Ti", "RTX 5080", "RTX 5090"]   # [ASSUMED] PC-side GPU worst/normal/best
EXT_LINK_CAP_W = {"RTX 5070 Ti": 300.0, "RTX 5080": 360.0, "RTX 5090": 575.0}

def amdahl(s_mem, f):
    return 1.0 / ((1.0 - f) + f / s_mem)

def stageA_speedup(i, f, optimistic=False):
    s_mem = U17[i] / U_BASE
    if optimistic:
        s_mem *= S18A[i]   # upper bound only: dispatch gain may overlap utilization gain
    return amdahl(s_mem, f)

def rt_fps_for(i, P, gpu=None, law="cubic"):
    """RT fps at graphics power P. gpu=None -> Dec 14 in-range choice.
    Returns (gpu name, fps, in_range flag, power actually used)."""
    if gpu is None:
        ch = choose(i, P)
        if ch is None:
            return (None, None, False, P)
        n = ch[0]
    else:
        n = gpu
    bw, tf, rs, rt = GPUS[n]
    inr = P >= RANGE * bw
    if law == "cubic":
        c = clock_ratio(P, bw)
    else:  # pessimistic: fps proportional to power
        c = 1.0 if P >= bw else P / bw
    used = min(P, bw)
    return (n, rt * c, inr, used)

out = {"cases": CASES, "stages": {}, "checks": []}

# ---------------------------------------------------------------- 0. baseline replication
base = []
for i in range(3):
    P = gpu_budget(i, HEAT[i])
    n, fps, inr, used = rt_fps_for(i, P)
    ch = choose(i, P)
    base.append({"gpu": n, "graphics_w_budget": P, "graphics_w_used": used,
                 "raster_fps": ch[1], "rt_fps": fps, "in_range": inr})
for i in range(3):
    assert abs(base[i]["graphics_w_budget"] - BASE_EXPECT["gpu_w"][i]) < 1e-9, base[i]
    assert abs(base[i]["raster_fps"] - BASE_EXPECT["raster"][i]) < 1e-9, base[i]
    assert abs(base[i]["rt_fps"] - BASE_EXPECT["rt"][i]) < 1e-9, base[i]
p60 = 575.0 * (60.0 / 64.1) ** 3
assert abs(p60 - BASE_EXPECT["p60_5090"]) < 1e-9
assert abs(p60 - base[2]["graphics_w_budget"] - BASE_EXPECT["shortfall"]) < 1e-9
assert [b["gpu"] for b in base] == ["RTX 5070 Ti", "RTX 5080", "RTX 5080"]
out["checks"].append("Baseline replicated exactly: graphics W, raster fps, RT fps, 5090 60-fps power 471.57145351090867 W, shortfall 148.96863601479862 W")
out["stages"]["baseline"] = base

# ---------------------------------------------------------------- A. Syldrun + HBM/4-mode, same watts
A = []
for i in range(3):
    row = {"graphics_w_used": base[i]["graphics_w_used"], "gpu": base[i]["gpu"], "by_f": {}}
    for f in F_MEM:
        s = stageA_speedup(i, f)
        so = stageA_speedup(i, f, optimistic=True)
        row["by_f"][str(f)] = {"speedup": s, "rt_fps": base[i]["rt_fps"] * s,
                               "naive_speedup_upper": U17[i] / U_BASE,
                               "dispatch_plus_upper": so, "rt_fps_dispatch_plus_upper": base[i]["rt_fps"] * so}
    row["rt_fps"] = row["by_f"][str(F_CENTRAL)]["rt_fps"]
    A.append(row)
out["stages"]["A_syldrun_hbm"] = A
out["util_gain_u17_over_0p52"] = [u / U_BASE for u in U17]

# ---------------------------------------------------------------- B. Tier 3 liquid block
def liquid_budget(i, bound):
    if bound == "primary":
        heat = HEAT[i]
    else:
        heat = max(HEAT[i], LIQ_HEAT_UPPER[i])
    P = gpu_budget(i, heat, extra_internal_w=PUMP_W[i])
    return P * (1.0 - POT[i]), heat

B = []
for i in range(3):
    row = {}
    for bound in ["primary", "upper"]:
        P, heat = liquid_budget(i, bound)
        # retail software: keep baseline GPU choice; also test 5090 swap if in range
        n, fps, inr, used = rt_fps_for(i, P, gpu=base[i]["gpu"])
        n5090, fps5090, inr5090, used5090 = rt_fps_for(i, P, gpu="RTX 5090")
        sub = {"heat_w": heat, "graphics_w_budget_after_pump_potting": P,
               "gpu": n, "graphics_w_used": used, "rt_fps_retail": fps,
               "rt_fps_retail_linear_law": rt_fps_for(i, P, gpu=base[i]["gpu"], law="linear")[1],
               "rtx5090_swap_rt_fps_indicative": fps5090, "rtx5090_in_range": inr5090,
               "rtx5090_cap_fraction": P / 575.0, "by_f": {}}
        for f in F_MEM:
            s = stageA_speedup(i, f)
            sub["by_f"][str(f)] = {"rt_fps_with_A": fps * s,
                                   "rtx5090_with_A_indicative": fps5090 * s}
        sub["rt_fps_with_A"] = sub["by_f"][str(F_CENTRAL)]["rt_fps_with_A"]
        row[bound] = sub
    B.append(row)
out["stages"]["B_tier3_liquid"] = B

# ---------------------------------------------------------------- C. OCuLink tandem (retail console + external GPU)
def ext_fps(i):
    n = EXT_GPU[i]
    return n, GPUS[n][3]   # stock RT fps, external PC has its own cooling [PUBLISHED fps]

C = []
for i in range(3):
    n, e = ext_fps(i)
    add = MG_EFF[i] * e
    C.append({"external_gpu": n, "external_stock_rt_fps": e, "mg_eff": MG_EFF[i],
              "added_fps": add,
              "rt_fps_retail_console_plus_tandem": base[i]["rt_fps"] + add,
              "link_share_4k120": FRAME_4K120_GBPS / OCULINK_GBPS})
out["stages"]["C_tandem_on_baseline"] = C

# ---------------------------------------------------------------- Full stacks
FS = []
for i in range(3):
    n, e = ext_fps(i)
    row = {}
    for bound in ["primary", "upper"]:
        st = B[i][bound]
        row[bound] = {"by_f": {}}
        for f in F_MEM:
            s = stageA_speedup(i, f)
            standalone = st["by_f"][str(f)]["rt_fps_with_A"]
            # external GPU gets no Syldrun credit (PC software stack not the runtime) [conservative]
            tandem = standalone + MG_EFF[i] * e
            # optimistic: external GPU also gets the Stage A gain
            tandem_opt = standalone + MG_EFF[i] * e * s
            s5090 = st["by_f"][str(f)]["rtx5090_with_A_indicative"]
            row[bound]["by_f"][str(f)] = {
                "standalone_full_rt_fps": standalone,
                "tandem_full_rt_fps": tandem,
                "tandem_full_rt_fps_ext_with_A": tandem_opt,
                "standalone_5090_swap_with_A_indicative": s5090,
                "tandem_5090_swap_rt_fps_indicative": s5090 + MG_EFF[i] * e,
            }
        c = row[bound]["by_f"][str(F_CENTRAL)]
        row[bound].update(c)
    FS.append(row)
out["stages"]["full_stack"] = FS

# ---------------------------------------------------------------- what would be needed
need = []
for i in range(3):
    b = base[i]["rt_fps"]
    s_needed = 60.0 / b
    # memory-portion speedup required at central f
    f = F_CENTRAL
    # s_needed = 1/((1-f)+f/s_mem) -> s_mem = f / (1/s_needed - (1-f))
    denom = 1.0 / s_needed - (1.0 - f)
    s_mem_needed = f / denom if denom > 0 else float("inf")
    need.append({"speedup_needed_for_60": s_needed, "speedup_needed_for_120": 120.0 / b,
                 "memory_portion_speedup_needed_at_f0p5": s_mem_needed,
                 "modeled_memory_portion_speedup": U17[i] / U_BASE})
out["needed"] = need

# ---------------------------------------------------------------- sanity assertions
for i in range(3):
    for f in F_MEM:
        s = stageA_speedup(i, f)
        assert 1.0 <= s <= U17[i] / U_BASE + 1e-12, (i, f, s)       # Amdahl never exceeds memory-portion gain
        assert stageA_speedup(i, f, True) >= s
    assert 0 < POT[i] < 1 and PUMP_W[i] >= 0
    assert 0 < MG_EFF[i] <= 1.0
    # primary liquid never raises the budget above baseline
    assert B[i]["primary"]["graphics_w_budget_after_pump_potting"] < base[i]["graphics_w_budget"]
    assert B[i]["primary"]["rt_fps_retail"] <= base[i]["rt_fps"] + 1e-12
    # upper bound budget check
    assert B[i]["upper"]["graphics_w_budget_after_pump_potting"] >= B[i]["primary"]["graphics_w_budget_after_pump_potting"]
    for bound in ["primary", "upper"]:
        c = FS[i][bound]["by_f"]
        assert c["0.3"]["standalone_full_rt_fps"] <= c["0.5"]["standalone_full_rt_fps"] <= c["0.7"]["standalone_full_rt_fps"]
        assert c["0.5"]["tandem_full_rt_fps"] >= c["0.5"]["standalone_full_rt_fps"]
        assert c["0.5"]["tandem_full_rt_fps_ext_with_A"] >= c["0.5"]["tandem_full_rt_fps"]
    # no result may exceed physical ceilings: sum of both GPUs at stock with full Stage A naive gain
out["checks"].append("Amdahl speedups bounded by memory-portion gain; penalties non-negative; efficiencies sub-unity; f sweep monotonic; tandem >= standalone")
out["checks"].append("Primary Tier 3 liquid budget below baseline budget (pump + potting deducted, no sustained-watt gain per Dec 12 loop 5.4)")

with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump(out, fh, indent=2)
os.chmod(os.path.join(HERE, "results.json"), 0o600)

# console print
def fl(x):
    return "n/a" if x is None else ("%.4f" % x)
print("baseline", [(b["gpu"], repr(b["graphics_w_budget"]), repr(b["rt_fps"])) for b in base])
print("util gain", out["util_gain_u17_over_0p52"])
for i in range(3):
    print(CASES[i])
    print("  A f0.3/0.5/0.7", [fl(A[i]["by_f"][str(f)]["rt_fps"]) for f in F_MEM], "speed", [fl(A[i]["by_f"][str(f)]["speedup"]) for f in F_MEM])
    print("  A dispatch+ upper", [fl(A[i]["by_f"][str(f)]["rt_fps_dispatch_plus_upper"]) for f in F_MEM])
    for bound in ["primary", "upper"]:
        b = B[i][bound]
        print("  B", bound, "budget", fl(b["graphics_w_budget_after_pump_potting"]), "used", fl(b["graphics_w_used"]), b["gpu"], "retail", fl(b["rt_fps_retail"]), "lin", fl(b["rt_fps_retail_linear_law"]),
              "+A", [fl(b["by_f"][str(f)]["rt_fps_with_A"]) for f in F_MEM],
              "5090", fl(b["rtx5090_swap_rt_fps_indicative"]), "cap", fl(b["rtx5090_cap_fraction"]), [fl(b["by_f"][str(f)]["rtx5090_with_A_indicative"]) for f in F_MEM])
    c = C[i]
    print("  C", c["external_gpu"], fl(c["external_stock_rt_fps"]), fl(c["rt_fps_retail_console_plus_tandem"]))
    for bound in ["primary", "upper"]:
        fs = FS[i][bound]
        print("  FULL", bound, "standalone", [fl(fs["by_f"][str(f)]["standalone_full_rt_fps"]) for f in F_MEM],
              "tandem", [fl(fs["by_f"][str(f)]["tandem_full_rt_fps"]) for f in F_MEM],
              "tandem extA", [fl(fs["by_f"][str(f)]["tandem_full_rt_fps_ext_with_A"]) for f in F_MEM],
              "5090 standalone", fl(fs["by_f"]["0.5"]["standalone_5090_swap_with_A_indicative"]),
              "5090 tandem", fl(fs["by_f"]["0.5"]["tandem_5090_swap_rt_fps_indicative"]))
    print("  need", need[i])
