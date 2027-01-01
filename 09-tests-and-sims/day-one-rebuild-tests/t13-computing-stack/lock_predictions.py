"""STEP 1: Lock blind first-principles predictions BEFORE comparing with published measurements."""
import datetime, hashlib, json, math

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t13-computing-stack"

# First-principles calculations (no tuning to published tables):
# 1. GB200 NVL72: 72 GPUs x 208B transistors, ~1400 W GPU + 150 W CPU/switch/cooling overhead per GPU = 1550 W/GPU -> 111.6 kW rack
#    Compute: 72 GPUs x ~4.5 PFLOPS dense FP8 = 324 PFLOPS dense FP8 (648 PFLOPS sparse)
#    HBM: 72 GPUs x 192 GB HBM3e = 13.82 TB
gb200_power_kw = 72 * 1.55
gb200_fp8_pflops = 72 * 4.5
gb200_hbm_tb = 72 * 0.192

# 2. GB300 NVL72: 72 GPUs x 288 GB HBM3e = 20.74 TB, ~1.8 kW/GPU rack envelope = 129.6 kW
gb300_hbm_tb = 72 * 0.288
gb300_power_kw = 72 * 1.80

# 3. AMD MI355X (8-GPU node x 8 nodes = 64 GPUs/rack): 64 x 288 GB = 18.43 TB HBM3e; 64 x 5.0 PFLOPS dense FP8 = 320 PFLOPS
mi355x_hbm_tb = 64 * 0.288
mi355x_fp8_pflops = 64 * 5.0

# 4. Horowitz 45 nm -> 4 nm scaling (~0.25x capacitance * (0.75/1.0)^2 voltage = 0.14x energy):
#    45 nm FP16 MAC = 1.1 pJ -> 4 nm = 154 fJ; 45 nm INT8 MAC = 0.2 pJ -> 4 nm = 28 fJ
fp16_4nm_fj = 1100.0 * 0.14
int8_4nm_fj = 200.0 * 0.14

# 5. Copper vs Optical crossover distance:
#    On-package / PCB copper wire: ~50 fJ/bit/mm (0.05 pJ/bit/mm) vs Co-packaged optical Tx+Rx ~2.0 pJ/bit -> crossover = 2.0 / 0.05 = 40.0 mm
#    (Or on-die unbuffered RC wire at ~0.5 pJ/bit/mm -> 2.0 / 0.5 = 4.0 mm)
cu_opt_pkg_mm = 2.0 / 0.05
cu_opt_die_mm = 2.0 / 0.5

# 6. CPU blind prediction on 8-core Intel Xeon AVX-512 (2.5 GHz est x 8 cores x 32 FP32 FLOPs/cycle/core * 0.45 eff = 288 GFLOPS)
cpu_fp32_gflops_pred = 2.5 * 8 * 32 * 0.45

preds = {
    "locked_at_pt": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S PT"),
    "predictions": [
        {"metric": "GB200 NVL72 rack power (kW)", "predicted": round(gb200_power_kw, 1)},
        {"metric": "GB200 NVL72 dense FP8 compute (PFLOPS)", "predicted": round(gb200_fp8_pflops, 1)},
        {"metric": "GB200 NVL72 HBM3e capacity (TB)", "predicted": round(gb200_hbm_tb, 2)},
        {"metric": "GB300 NVL72 HBM3e capacity (TB)", "predicted": round(gb300_hbm_tb, 2)},
        {"metric": "GB300 NVL72 rack power (kW)", "predicted": round(gb300_power_kw, 1)},
        {"metric": "AMD MI355X 64-GPU rack HBM3e (TB)", "predicted": round(mi355x_hbm_tb, 2)},
        {"metric": "4 nm FP16 MAC energy (fJ/op)", "predicted": round(fp16_4nm_fj, 1)},
        {"metric": "4 nm INT8 MAC energy (fJ/op)", "predicted": round(int8_4nm_fj, 1)},
        {"metric": "On-die copper vs optical energy crossover (mm)", "predicted": round(cu_opt_die_mm, 2)},
        {"metric": "Package/PCB copper vs optical energy crossover (mm)", "predicted": round(cu_opt_pkg_mm, 1)},
        {"metric": "Host 8-core Xeon AVX-512 FP32 GEMM (GFLOPS)", "predicted": round(cpu_fp32_gflops_pred, 1)},
    ]
}
raw = json.dumps(preds, indent=2)
open(f"{work}/PREDICTIONS-LOCKED.json", "w").write(raw + "\n")
sha = hashlib.sha256((raw + "\n").encode()).hexdigest()
open(f"{work}/LOCK.txt", "w").write(f"PREDICTIONS-LOCKED.json\nlocked_at_pt: {preds['locked_at_pt']}\nsha256: {sha}\n")
print("LOCKED PREDICTIONS SHA-256:", sha)
