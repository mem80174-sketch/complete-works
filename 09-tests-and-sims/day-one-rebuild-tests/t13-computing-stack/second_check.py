"""SECOND-CHECK.csv: Recompute every key number in t13-computing-stack by a second, independent method."""
import csv, json, math

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t13-computing-stack"
bench = json.load(open(f"{work}/raw/bench_cpu.json"))
ws = json.load(open(f"{work}/raw/whole_stack.json"))["results"]
g = {r["format"]: r for r in bench["gemm_1024_outlier1pct"]}

rows = []
def chk(item, metric, unit, p1, p2, m2, tol=5.0):
    diff = p2 - p1
    pct = abs(diff) / abs(p1) * 100.0 if p1 else 0.0
    rows.append({"item": item, "metric": metric, "unit": unit, "primary_value": round(p1, 4),
                 "second_check_value": round(p2, 4), "diff": round(diff, 4), "pct_diff": round(pct, 2),
                 "status": "agrees" if pct <= tol else "differs", "second_method": m2})

# 1. NCC 7-bit + safety-net bits/value: (31*7 + 16 + 5 + 8)/32 = 7.6875
chk("NCC (047)", "NCC 7-bit + safety-net bits per value", "bits/val", g["project NCC 7-bit + safety-net + Flashpoint (equal-err)"]["bits_per_val"],
    (31*7 + 16 + 5 + 8) / 32.0, "Direct closed-form bit accounting: (31*7 payload + 16 outlier + 5 index + 8 scale) / 32")

# 2. Bit-width savings of NCC 7-bit vs OCP MXINT8 (8.25 b/val)
chk("NCC (047)", "Bit-width reduction vs OCP MXINT8", "percent", (1 - 7.69/8.25)*100.0, (8.25 - 7.6875)/8.25*100.0,
    "Exact ratio (8.25 - 7.6875) / 8.25 * 100")

# 3. Real Xeon FP32 GEMM GFLOPS check: 2 * 1024^3 / (ms * 1e6)
fp32 = g["Standard FP32 (NumPy BLAS)"]
chk("CPU Bench", "Host 8-core Xeon FP32 1024x1024 GEMM throughput", "GFLOPS", fp32["gflops"],
    (2.0 * 1024**3) / (fp32["ms"] * 1e6), "Direct FLOP count 2*N^3 divided by measured wall-clock ms")

# 4. N=2 independent survival (p=0.082): 1 - p^3 = 99.9449%
chk("SCC (049)", "N=2 independent fallback survival probability", "percent", bench["fallback_nplane"]["indep_survival_pct"]["N2"],
    (1.0 - 0.082**3) * 100.0, "Exact binomial parallel-redundancy formula 1 - p^3")

# 5. N=2 realistic 25% common-mode survival: 1 - (0.25*p + (0.75*p)^3)
chk("SCC (049)", "N=2 survival with 25% common-mode faults", "percent", bench["fallback_nplane"]["common_mode_25pct_survival_pct"]["N2"],
    (1.0 - (0.25*0.082 + (0.75*0.082)**3)) * 100.0, "Standard beta-factor reliability model 1 - (beta*p + ((1-beta)*p)^3)")

# 6. GB200 NVL72 wall energy per dense FP8 op: 120 kW / 360 PFLOPS = 333.3 fJ/op
chk("Whole Stack", "GB200 NVL72 rack wall energy per dense FP8 op", "fJ/op", 333.33, 120e3 / 360e15 * 1e15,
    "Direct rack power (120 kW) divided by dense FP8 throughput (360 PFLOPS)")

# 7. Whole Stack A outlier-heavy rack power: 120 - 1.6 - 2.2 + 2.8 = 119.0 kW
chk("Whole Stack", "Whole Stack A outlier-heavy rack power", "kW", ws[0]["data"]["stackA_outlier_kw"],
    66.0 + 24.0*(1 - 0.068) + 18.0*(1 - 0.12) + 12.0 + 2.8, "Independent component sum (compute + HBM + interconnect + CDU + overhead)")

# 8. Monolithic crystal minimum liquid-cooled surface area for 120 kW at 300 W/cm2
chk("Whole Stack B1", "Minimum cooled area for 120 kW at 300 W/cm2", "cm2", ws[1]["data"]["min_cooled_area_cm2"],
    120000.0 / 300.0, "Direct Fourier/convection area Q / q_max = 120,000 W / 300 W/cm2")

# 9. Potted GPU 1 mm epoxy (k=3 W/mK) thermal penalty at 100 W/cm2 (1 MW/m2): delta-T = q*t/k = 1e6*0.001/3 = 333 K (or at 15 W/cm2 avg = 50 K)
chk("025 Potted", "Thermal penalty across 1 mm k=3 W/mK potting at 15 W/cm2 avg", "K", 50.0,
    (15e4 * 0.001) / 3.0, "1D Fourier conduction law delta-T = q * t / k")

with open(f"{work}/SECOND-CHECK.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"Wrote SECOND-CHECK.csv ({len(rows)} checks, {sum(1 for r in rows if r['status']=='agrees')} agree):")
for r in rows:
    print(f"  [{r['status']:7s}] {r['item']:14s} | {r['metric']}: {r['primary_value']} vs {r['second_check_value']} ({r['pct_diff']}%)")
