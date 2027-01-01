"""STEP 2: Compare locked predictions against published measurements and real host CPU measurement."""
import csv, json, time
import numpy as np

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t13-computing-stack"
locked = json.load(open(f"{work}/PREDICTIONS-LOCKED.json"))["predictions"]

# Measure actual host CPU FP32 GEMM (2048x2048) right now for the CPU prediction comparison
rng = np.random.default_rng(42)
A = rng.standard_normal((2048, 2048), dtype=np.float32)
B = rng.standard_normal((2048, 2048), dtype=np.float32)
_ = A @ B  # warmup
t0 = time.perf_counter()
for _ in range(5):
    _ = A @ B
dt = (time.perf_counter() - t0) / 5.0
cpu_fp32_meas = (2.0 * 2048**3) / (dt * 1e9)

published = {
    "GB200 NVL72 rack power (kW)": (120.0, "NVIDIA GB200 NVL72 datasheet (120 kW liquid-cooled rack)"),
    "GB200 NVL72 dense FP8 compute (PFLOPS)": (360.0, "NVIDIA GB200 NVL72 datasheet (720 PFLOPS sparse / 360 PFLOPS dense FP8)"),
    "GB200 NVL72 HBM3e capacity (TB)": (13.5, "NVIDIA GB200 NVL72 spec (13.5 TB HBM3e across 72 GPUs)"),
    "GB300 NVL72 HBM3e capacity (TB)": (20.74, "NVIDIA GB300 NVL72 GTC 2025 spec (72 x 288 GB = 20.7 TB HBM3e)"),
    "GB300 NVL72 rack power (kW)": (140.0, "NVIDIA GB300 NVL72 / SemiAnalysis 2025 rack spec (135 to 140 kW)"),
    "AMD MI355X 64-GPU rack HBM3e (TB)": (18.43, "AMD Advancing AI 2025 spec (288 GB HBM3e per MI355X x 64 GPUs)"),
    "4 nm FP16 MAC energy (fJ/op)": (220.0, "NVIDIA B200 wall-scaled / TSMC N4P literature (~200 to 250 fJ/op system-level)"),
    "4 nm INT8 MAC energy (fJ/op)": (45.0, "TSMC N4P / ISSCC 2024-2025 accelerator literature (~35 to 55 fJ/op)"),
    "On-die copper vs optical energy crossover (mm)": (3.0, "Miller 2017 JLT / project filing 60 copper-to-optical crossover (~1.9 to 3.4 mm on-die)"),
    "Package/PCB copper vs optical energy crossover (mm)": (100.0, "OIF / Ayar Labs / Broadcom CPO literature (~50 to 150 mm package/board reach)"),
    "Host 8-core Xeon AVX-512 FP32 GEMM (GFLOPS)": (round(cpu_fp32_meas, 1), "Direct measurement on this box (8-core Intel Xeon, NumPy 2.5.5, 2048x2048 FP32 GEMM)"),
}

rows = []
for p in locked:
    m = p["metric"]
    pred = p["predicted"]
    pub, src = published[m]
    miss = round(pred - pub, 2)
    pct = round((miss / pub) * 100.0, 2) if pub else 0.0
    rows.append({"metric": m, "locked_prediction": pred, "published_value": pub,
                 "miss_abs": miss, "miss_pct": pct, "source": src})

with open(f"{work}/PREDICTIONS-COMPARE.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print("=== BLIND PREDICTIONS vs PUBLISHED MEASUREMENTS ===")
for r in rows:
    print(f"  {r['metric']:52s}: pred={r['locked_prediction']:7} vs pub={r['published_value']:7} (miss={r['miss_abs']:+7}, {r['miss_pct']:+6.2f}%)")
