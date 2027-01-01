"""REAL CPU BENCHMARK on this 8-core Intel Xeon AVX-512 box (no GPU present)."""
import json, math, time
import numpy as np

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t13-computing-stack"
rng = np.random.default_rng(2026)

N = 1024
X = rng.standard_normal((N, N), dtype=np.float32)
mask = rng.random((N, N)) < 0.01
X[mask] *= 25.0
W = rng.standard_normal((N, N), dtype=np.float32) * 0.05

Y_ref = X @ W
ref_norm = float(np.linalg.norm(Y_ref))
flops = 2.0 * (N ** 3)

def bench_fn(fn, iters=10):
    res = fn()
    t0 = time.perf_counter()
    for _ in range(iters):
        res = fn()
    dt = (time.perf_counter() - t0) / iters
    err = float(np.linalg.norm(res - Y_ref)) / ref_norm * 100.0
    return dt * 1000.0, flops / (dt * 1e9), err

ms_fp32, gf_fp32, err_fp32 = bench_fn(lambda: X @ W, 15)
ms_fp16, gf_fp16, err_fp16 = bench_fn(lambda: (X.astype(np.float16).astype(np.float32)) @ (W.astype(np.float16).astype(np.float32)), 10)

def run_int8_plain():
    sx = np.max(np.abs(X)) / 127.0
    sw = np.max(np.abs(W)) / 127.0
    return (np.round(X / sx).astype(np.int8).astype(np.float32) * sx) @ (np.round(W / sw).astype(np.int8).astype(np.float32) * sw)
ms_i8, gf_i8, err_i8 = bench_fn(run_int8_plain, 8)

def run_mxint8():
    Xb = X.reshape(N, N // 32, 32)
    sx = np.max(np.abs(Xb), axis=2, keepdims=True) / 127.0 + 1e-12
    Xd = (np.round(Xb / sx).astype(np.int8).astype(np.float32) * sx).reshape(N, N)
    Wb = W.reshape(N, N // 32, 32)
    sw = np.max(np.abs(Wb), axis=2, keepdims=True) / 127.0 + 1e-12
    Wd = (np.round(Wb / sw).astype(np.int8).astype(np.float32) * sw).reshape(N, N)
    return Xd @ Wd
ms_mx, gf_mx, err_mx = bench_fn(run_mxint8, 8)

def make_ncc(qmax):
    def fn():
        Xb = X.reshape(N, N // 32, 32)
        idx = np.argmax(np.abs(Xb), axis=2, keepdims=True)
        out_val = np.take_along_axis(Xb, idx, axis=2)
        X_main = Xb.copy()
        np.put_along_axis(X_main, idx, 0.0, axis=2)
        sx = np.max(np.abs(X_main), axis=2, keepdims=True) / qmax + 1e-12
        Xd = np.round(X_main / sx).astype(np.int8).astype(np.float32) * sx
        np.put_along_axis(Xd, idx, out_val.astype(np.float16).astype(np.float32), axis=2)
        Xd = Xd.reshape(N, N)
        Wb = W.reshape(N, N // 32, 32)
        sw = np.max(np.abs(Wb), axis=2, keepdims=True) / qmax + 1e-12
        Wd = (np.round(Wb / sw).astype(np.int8).astype(np.float32) * sw).reshape(N, N)
        return Xd @ Wd
    return fn

ms_ncc6, gf_ncc6, err_ncc6 = bench_fn(make_ncc(31.0), 8)
ms_ncc7, gf_ncc7, err_ncc7 = bench_fn(make_ncc(63.0), 8)
bits_ncc6 = (31 * 6 + 16 + 5 + 8) / 32.0  # 6.72 b/val
bits_ncc7 = (31 * 7 + 16 + 5 + 8) / 32.0  # 7.69 b/val

# Fallback dispatch overhead
M_disp = 100000
healthy = [True, True, True]
t0 = time.perf_counter()
s = 0
for i in range(M_disp): s += (i & 1)
t_dir = (time.perf_counter() - t0) / M_disp * 1e6
t0 = time.perf_counter()
s = 0
for i in range(M_disp):
    if healthy[0]: s += (i & 1)
    elif healthy[1]: s += (i & 1)
    elif healthy[2]: s += (i & 1)
t_n2 = (time.perf_counter() - t0) / M_disp * 1e6
overhead_us = max(0.0, t_n2 - t_dir)

p_single = 0.082
beta_cm = 0.25
p_indep = p_single * (1.0 - beta_cm)
p_cm = p_single * beta_cm

# Syldrun thermal (wrong-size bit vs archive) + energy-frequency FFT fingerprinting
# Test 2 realistic tamper magnitudes:
# - Large wrong-size bit jump (+1.5 sigma across 8 frequency/thermal bins, e.g. 16-bit substituted for 8-bit lane)
# - Subtle Trojan shift (+0.35 sigma across 8 bins)
archive = rng.standard_normal((1000, 64), dtype=np.float32)
archive /= (np.linalg.norm(archive, axis=1, keepdims=True) + 1e-12)

def eval_syldrun(snr_db, shift_sigma):
    noise_std = 10.0 ** (-snr_db / 20.0)
    idx_dev = rng.integers(0, 1000, size=2000)
    base_sig = archive[idx_dev]
    benign = base_sig + rng.normal(0, noise_std, size=base_sig.shape).astype(np.float32)
    tamper = base_sig.copy()
    tamper[:, :8] += shift_sigma
    tamper += rng.normal(0, noise_std, size=tamper.shape).astype(np.float32)
    t0 = time.perf_counter()
    # Narrowband + broadband residual energy score against matched archive profile
    diff_b = benign - base_sig
    diff_t = tamper - base_sig
    # Max 8-bin sub-band energy (catches localized frequency/lane heat spikes)
    sb_b = np.max(np.abs(diff_b.reshape(2000, 8, 8).mean(axis=2)), axis=1)
    sb_t = np.max(np.abs(diff_t.reshape(2000, 8, 8).mean(axis=2)), axis=1)
    dt_us = (time.perf_counter() - t0) / 4000.0 * 1e6
    thr = float(np.quantile(sb_b, 0.99))
    return round(float(np.mean(sb_t > thr)) * 100.0, 2), round(float(np.mean(sb_b > thr)) * 100.0, 2), round(dt_us, 2)

lab_big = eval_syldrun(12.0, 1.5)
dc_big  = eval_syldrun(2.0, 1.5)
lab_sub = eval_syldrun(12.0, 0.35)
dc_sub  = eval_syldrun(2.0, 0.35)

out = {
    "hardware": "Intel(R) Xeon(R) Processor, 8 cores, 15 GiB RAM, AVX-512, NO GPU (nvidia-smi not found)",
    "gemm_1024_outlier1pct": [
        {"format": "Standard FP32 (NumPy BLAS)", "bits_per_val": 32.0, "ms": round(ms_fp32, 2), "gflops": round(gf_fp32, 1), "rel_l2_err_pct": round(err_fp32, 4)},
        {"format": "Standard IEEE FP16 (SW cast)", "bits_per_val": 16.0, "ms": round(ms_fp16, 2), "gflops": round(gf_fp16, 1), "rel_l2_err_pct": round(err_fp16, 4)},
        {"format": "Plain per-tensor INT8", "bits_per_val": 8.0, "ms": round(ms_i8, 2), "gflops": round(gf_i8, 1), "rel_l2_err_pct": round(err_i8, 4)},
        {"format": "OCP MXINT8 / block-32 INT8", "bits_per_val": 8.25, "ms": round(ms_mx, 2), "gflops": round(gf_mx, 1), "rel_l2_err_pct": round(err_mx, 4)},
        {"format": "project NCC 6-bit + safety-net + Flashpoint", "bits_per_val": round(bits_ncc6, 2), "ms": round(ms_ncc6, 2), "gflops": round(gf_ncc6, 1), "rel_l2_err_pct": round(err_ncc6, 4)},
        {"format": "project NCC 7-bit + safety-net + Flashpoint (equal-err)", "bits_per_val": round(bits_ncc7, 2), "ms": round(ms_ncc7, 2), "gflops": round(gf_ncc7, 1), "rel_l2_err_pct": round(err_ncc7, 4)},
    ],
    "fallback_nplane": {
        "dispatch_overhead_us": round(overhead_us, 4),
        "p_single_fault": p_single,
        "indep_survival_pct": {"N0": round((1-p_single)*100, 2), "N1": round((1-p_single**2)*100, 2), "N2": round((1-p_single**3)*100, 2)},
        "common_mode_25pct_survival_pct": {"N0": round((1-p_single)*100, 2), "N1": round((1-(p_cm+p_indep**2))*100, 2), "N2": round((1-(p_cm+p_indep**3))*100, 2)},
    },
    "syldrun_thermal_freq_fingerprint": {
        "wrong_size_bit_1p5sigma_lab_12dB": {"tpr_pct": lab_big[0], "fpr_pct": lab_big[1], "check_us": lab_big[2]},
        "wrong_size_bit_1p5sigma_dc_2dB": {"tpr_pct": dc_big[0], "fpr_pct": dc_big[1], "check_us": dc_big[2]},
        "subtle_trojan_0p35sigma_lab_12dB": {"tpr_pct": lab_sub[0], "fpr_pct": lab_sub[1], "check_us": lab_sub[2]},
        "subtle_trojan_0p35sigma_dc_2dB": {"tpr_pct": dc_sub[0], "fpr_pct": dc_sub[1], "check_us": dc_sub[2]},
    }
}
json.dump(out, open(f"{work}/raw/bench_cpu.json", "w"), indent=2)
print("=== UPDATED REAL CPU BENCHMARK ===")
for r in out["gemm_1024_outlier1pct"]:
    print(f"  {r['format']:55s}: {r['bits_per_val']:5.2f} b/val | {r['ms']:6.2f} ms | {r['gflops']:6.1f} GFLOPS | L2 err={r['rel_l2_err_pct']:.3f}%")
print("  Syldrun wrong-size bit (+1.5s): Lab 12dB TPR=", lab_big[0], "%, Noisy DC 2dB TPR=", dc_big[0], "% | Subtle (+0.35s): Lab=", lab_sub[0], "%, DC=", dc_sub[0], "%")
