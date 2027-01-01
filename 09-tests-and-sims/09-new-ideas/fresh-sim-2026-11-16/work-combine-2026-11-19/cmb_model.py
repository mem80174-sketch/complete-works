#!/usr/bin/env python3
"""COMBINE-AI-SI model (19 Nov 2026). Rack-level roofline stack model: PUBLIC compute dies and public AI workloads (modelled only) + the pieces as modelled in the checkpoints.
Tags: [PUB] public figure with source (see report sec. 8); [SIM] number read from the saved race checkpoints; [A] assumption (declared, varied worst/mid/best).
Worst/mid/best = adverse-to-the-claim / middle / favourable-to-the-claim: the derating cases (SIM) AND the baseline-side assumptions that move against/with the claim.
Public baseline = Vera Rubin NVL72 (HBM4), same code with mem=HBM and every the-piece off. Compute dies are public in every stack (the inventions are the memory feed, CPU package/core, software, materials, cooling, sharing)."""
import os, sys, json, math, itertools
H = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; G1 = H + "/work-race-g1-2026-11-19"; CK = G1 + "/ck"; OLD = H + "/work-race-2026-11-18"
CASES = ("worst", "mid", "best")
# ---------------- public hardware profiles [PUB], sources in report sec. 8
HW = {
 "VR-NVL72": dict(N=72, F=17.5e15, B=19.44e12, C=288e9, L=3.0e12, Pcap=227e3, note="Vera Rubin NVL72: 288 GB HBM4, 1,400 TB/s rack (20.7 TB), FP8 training dense 17.5 PF/GPU, NVLink 216 TB/s rack, 227 kW MaxP (187 kW also published)"),
 "GB200-NVL72": dict(N=72, F=5.0e15, B=8.0e12, C=186e9, L=1.8e12, Pcap=72 * 1.87e3, note="GB200 NVL72: 186 GB HBM3e, 8 TB/s, FP8 dense 5 PF, NVLink 1.8 TB/s, all-in 1.87 kW per GPU"),
 "H100-SXM": dict(N=72, F=1.979e15, B=3.35e12, C=80e9, L=0.45e12, Pcap=72 * 1.37e3, note="H100 SXM: 80 GB HBM3, 3.35 TB/s, FP8 dense 1.979 PF, NVLink 0.45 TB/s per direction, all-in 1.37 kW per GPU")}
# ---------------- public AI workloads [PUB configs: Llama 3 paper Table 3; DeepSeek-V3 report]; modelled only
WL = {
 "train-70B": dict(kind="train", N=70.55e9, L=80, d=8192, s=8192),
 "train-405B": dict(kind="train", N=405.85e9, L=126, d=16384, s=8192),
 "prefill-70B-8k": dict(kind="prefill", N=70.55e9, L=80, d=8192, s=8192, G=8),
 "decode-70B-b256-8k": dict(kind="decode", N=70.55e9, Nact=70.55e9, Wb=70.55e9, L=80, d=8192, s=8192, b=256, kvb=327680, G=8),
 "decode-405B-b256-8k": dict(kind="decode", N=405.85e9, Nact=405.85e9, Wb=405.85e9, L=126, d=16384, s=8192, b=256, kvb=516096, G=18),
 "decode-MoE671B-b1024-8k": dict(kind="decode", N=671e9, Nact=37e9, Wb=671e9, L=61, d=7168, s=8192, b=1024, kvb=70272, G=36)}
# ---------------- case parameters
PUBCASE = {  # public-side efficiency, calibrated to Llama 3 405B public BF16 MFU 38/41/43% on H100 (eps_g, gamma assumed [A], beta solved)
 "worst": dict(eff_bw=0.70, eps=0.60, gam=0.18, alpha=8e-6, tau=0.08, mfu=0.38, e_hbm=2.5, Rtim_pub=6.5, amb=46.0, slope=0.003, fmax=1.03),
 "mid":   dict(eff_bw=0.80, eps=0.70, gam=0.12, alpha=5e-6, tau=0.05, mfu=0.41, e_hbm=3.25, Rtim_pub=10.0, amb=32.0, slope=0.004, fmax=1.06),
 "best":  dict(eff_bw=0.88, eps=0.80, gam=0.07, alpha=3e-6, tau=0.03, mfu=0.43, e_hbm=4.0, Rtim_pub=14.0, amb=22.0, slope=0.005, fmax=1.10)}
for c, p in PUBCASE.items: p["beta"] = (1 / p["mfu"] - 1 / p["eps"] - p["gam"]) / (989e12 / 3.35e12)
# ---------------- the data from checkpoints [SIM]
def _j(p): return json.load(open(p))
HERE_ = os.path.dirname(os.path.abspath(__file__))
def load_his:
    D = dict(om={}, route={}, tim={}, xc={}, brain={}, core={}, hops={})
    tiers = ["Gen-1|today", "Gen-1|near", "Gen-1|ceiling", "Gen-2|near", "Gen-2|ceiling"]
    for t in tiers:
        tn = t.replace("|", "_"); w = _j(f"{OLD}/ck_A/t1_{tn}.json")
        for c in CASES:
            r = w if c == "worst" else _j(f"{CK}/t1_A_{tn}_{c}.json")
            fin = r["final"][c] if c == "worst" else r["final"]; bas = r["baseline"][c] if c == "worst" else r["baseline"]
            for tune, src in (("saved", bas), ("tuned", fin)):
                for L in "CMP": D["om"][(t, L, tune, c)] = (src[L]["TBs"] / src[L]["wall_kW"], src[L]["TBs"], src[L]["wall_kW"])
    for c in CASES:
        a = _j(f"{CK}/t2_A_4096_{c}.json"); s = float(a["best"][-1]); D["route"][("saved", c)] = (a["the"], a["the"] * 1.05); D["route"][("tuned", c)] = (a["J"], a["J"] * (1 + s))
        t = _j(f"{CK}/t3_A_{c}.json"); D["tim"][("saved", c)] = 1 / t["J_base"]; D["tim"][("tuned", c)] = 1 / t["J"]
        dl = _j(f"{CK}/diamond_lanes.json"); D["tim"][("blend", c)] = 1 / dl[f"U1 TIM filler (diamond powder baseline)|{c}"]["A"]["J"]
        x = _j(HERE_ + "/xc_fair.json")[c]; D["xc"][c] = (x["W"] - 1.0, x["acc"])   # fair: work and accuracy of Syldrun-tuned sharing vs the same chips with their best fixed clock (xc_fair.py)
        b = _j(f"{CK}/brain_all.json"); k = "middle" if c == "mid" else c
        D["brain"][c] = b["software|" + k]["B"]["J"] / b["software|" + k]["A"]["J"]; D["core"][c] = b["cpu_core|" + k]["B"]["J"] / b["cpu_core|" + k]["A"]["J"]
    D["hops"] = {"worst": 7801 / 8374, "mid": 2881 / 2867, "best": 939 / 917}   # learned-store path hops last/first run (logged), >1 = worse
    D["core_power"] = {"worst": 0.09, "mid": 0.11, "best": 0.13}; D["core_delay"] = {"worst": 0.17, "mid": 0.22, "best": 0.28}   # the CPU report: 9-13% chip power, 17-28% memory delay
    return D
the = load_his
# ---------------- knob space (the options only)
MEM = ["HBM"] + [f"{t}/{L}" for t in ["Gen-1|today", "Gen-1|near", "Gen-1|ceiling", "Gen-2|near", "Gen-2|ceiling"] for L in "CMP"]
SPACE = [("mem", MEM), ("omtune", ["saved", "tuned"]), ("m", [1, 2, 3, 4, 6, 8]), ("tim", ["public", "saved", "tuned", "blend"]), ("fz", [0, 5, 10, 20]),
         ("route", ["saved", "tuned"]), ("xchip", [0, 1]), ("brains", [0, 1]), ("core", [0, 1]), ("qubit", [0, 1])]
NAMES = [n for n, _ in SPACE]
BASE = dict(mem="HBM", omtune="saved", m=1, tim="public", fz=0, route="saved", xchip=0, brains=0, core=0, qubit=0)
PD0, PL0, DIE_W, AREA = 1710.0, 190.0, 1900.0, 1600.0    # [A] die power split at nominal; GPU die heat 1.9 kW over 1,600 mm2 [A]
HOST_KW, FAB_KW, QUBIT_KW = 12.6e3, 24.0e3, 15.0e3        # [A] host CPUs, switches/NICs; [SIM] 15 kW classical qubit-control electronics (the cooling section)
ATTACH = 0.015                                             # [A] die power per extra 1x of fitted memory bandwidth
def _p_total(f, uc, mem_w, hw, host_scale, extra, fz_cop, hw_scale=1.0):
    dies = hw["N"] * (uc * PD0 * f ** 3 + PL0) * hw_scale; sub = dies + mem_w + HOST_KW * host_scale + FAB_KW
    base_sub = 209.8e3; other = 17.2e3 / base_sub * sub          # [A] 227 kW decomposition: dies 136.8, HBM 36.4 @3.25 pJ, host 12.6, fabric 24, other 17.2
    heat = sub + other + extra
    return sub + other + extra + (heat / fz_cop if fz_cop else 0.0), dies
def evaluate(cfg, wl, case, hw_name="VR-NVL72", detail=False, wf=1.0, kf=1.0):
    """returns dict: tps (rack tokens/s), R (reliability), J = tps*R^2, P (avg rack kW), Tj, f, parts"""
    hw = HW[hw_name]; pc = PUBCASE[case]; W = dict(WL[wl]); the = (cfg["mem"] != "HBM")
    if W["kind"] == "decode": W["Wb"] = W["Wb"] * wf; W["kvb"] = W["kvb"] * kf
    Fscale = 2.0 if (wf < 1.0 and W["kind"] != "train") else 1.0
    N = hw["N"]; Fp = hw["F"] * Fscale; Bp = hw["B"] * N; m = cfg["m"] if the else 1
    e_hbm = pc["e_hbm"]; eff_bw = pc["eff_bw"]
    # memory subsystem
    if the:
        t, L = cfg["mem"].split("/"); eff_tb_kw = the["om"][(t, L, cfg["omtune"], case)][0]
        rt, rt_succ = the["route"][(cfg["route"], case)]; phi = rt; R_route = rt_succ
        Bavail = Bp * m * phi; mem_eff = eff_tb_kw * 1e12 / 1e3   # B/s per W  (TB/s per kW -> B/s per W = 1e12/1e3)
    else:
        Bavail = Bp; phi = 1.0; R_route = 1.0; mem_eff = 1e12 / (8 * e_hbm * 1e-12 * 1e12) / 1.0   # B/s per W = 1/(8*e J per byte)  -> TB/s per kW
        mem_eff = 1.0 / (8 * e_hbm * 1e-12)
    Beff = Bavail * eff_bw
    # host / software
    host_scale = 1.0 - (the["core_power"][case] if cfg["core"] else 0.0)
    tau = pc["tau"] * (the["brain"][case] if cfg["brains"] else 1.0) * (1 - the["core_delay"][case] if cfg["core"] else 1.0)
    hop = the["hops"][case] if (cfg["brains"] and the) else 1.0
    alpha = pc["alpha"] * hop; gam = pc["gam"] * hop
    xg, xacc = the["xc"][case] if cfg["xchip"] else (0.0, 1.0)
    # thermal chain
    q = DIE_W / AREA; Rconv = (40.0 - q * pc["Rtim_pub"]) / DIE_W
    Rtim = pc["Rtim_pub"] if cfg["tim"] == "public" else the["tim"][(cfg["tim"], case)]
    Tin = 45.0 - cfg["fz"]; Tc = Tin; Trej = pc["amb"] + 10.0; lift = max(Trej - Tc, 3.0); cop = 0.55 * (Tc + 273.15) / lift if cfg["fz"] else 0.0
    extra = QUBIT_KW if cfg["qubit"] else 0.0
    fmax = pc["fmax"] if (the or cfg["tim"] != "public" or cfg["fz"] or cfg["xchip"]) else 1.0
    attach = 1 + ATTACH * (m - 1) if the else 1.0
    # workload roofline at clock f
    def step(f):
        Fe = Fp * N * f * pc["eps"]; kind = W["kind"]
        if kind == "train":
            fl = 6 * W["N"] + 12 * W["L"] * W["s"] * W["d"]; tc = fl / Fe; tm = pc["beta"] * fl / Beff
            t = (tc + tm) * (1 + gam * (1 - xg * 0.0)); ntok = 1.0; uc = tc / t; ub = tm / t
            return t, ntok, uc, ub, tm * Beff
        if kind == "prefill":
            G = W["G"]; rep = N // G; T = W["s"]; fl = 2 * W["N"] * T + 4 * W["L"] * W["s"] * W["d"] * T / 2; tc = fl / (Fe / rep); kvw = W["s"] * (WL["decode-70B-b256-8k"]["kvb"]); tm = (pc["beta"] * fl + kvw) / (Beff / rep)
            t = (tc + tm) * (1 + gam); return t, rep * T, tc / t * 1.0, tm / t, (pc["beta"] * fl + kvw) * rep
        G = W["G"]; rep = N // G; b = W["b"]; fl = 2 * W["Nact"] * b + 4 * W["L"] * b * W["s"] * W["d"]; tc = fl / (Fe / rep); by = W["Wb"] + b * W["s"] * W["kvb"]; tm = by / (Beff / rep)
        tcomm = 2 * W["L"] * alpha; t = max(tc, tm) * (1 + tau) + tcomm
        return t, rep * b, tc / t, tm / t, by * rep
    # fixed point on clock: thermal slope cap (the model: throughput per K), power cap
    f = 1.0
    for _ in range(40):
        t, ntok, uc, ub, bytes_step = step(f)
        used_bw = bytes_step / t                                         # B/s actually moved by the rack
        mem_w = used_bw / mem_eff * (1.0 if the else 1.0)
        Ptot, dies = _p_total(f, uc, mem_w, hw, host_scale, extra, cop)
        # power scaling for attach cost (the only)
        if attach != 1.0: Ptot += hw["N"] * PD0 * (attach - 1) * uc * f ** 3
        Pdie = (uc * PD0 * f ** 3 + PL0) * attach; Tj = Tin + Pdie * Rconv + Pdie / AREA * Rtim
        f_th = 1 + pc["slope"] * (85.0 - Tj) if Tj < 85.0 else 1.0 - pc["slope"] * (Tj - 85.0) * 2
        f_cap = min(fmax, f_th)
        if Ptot > hw["Pcap"]: f_new = max(0.5, f * (hw["Pcap"] / Ptot) ** (1 / 3.0) * 0.999)
        else: f_new = f_cap
        f_new = min(f_new, f_cap)
        if abs(f_new - f) < 1e-6: f = f_new; break
        f = 0.5 * f + 0.5 * f_new
    t, ntok, uc, ub, bytes_step = step(f); tps = ntok / t * (1 + xg)
    R = R_route * xacc
    out = dict(tps=tps, R=R, J=tps * R * R, P=Ptot / 1e3, Tj=Tj, f=f, ept=Ptot / tps)
    if detail: out.update(uc=uc, ub=ub, phi=phi, Bavail_TBs=Bavail / 1e12, mem_kW=mem_w / 1e3, tau=tau)
    return out
def cfg_of(p): return dict(zip(NAMES, p))
def Jp(p, wl, case, obj="speed"):
    r = evaluate(cfg_of(p), wl, case)
    return r["J"] if obj == "speed" else r["J"] / r["P"]      # speed = tokens/s x R^2 at the 227 kW cap; energy = tokens per joule x R^2
def n_inv(cfg):
    return int(cfg["mem"] != "HBM") + int(cfg["tim"] != "public") + int(cfg["fz"] > 0) + int(cfg["xchip"]) + int(cfg["brains"]) + int(cfg["core"]) + int(cfg["qubit"]) + int(cfg["m"] > 1 and cfg["mem"] != "HBM")
if __name__ == "__main__":
    import time
    for case in CASES:
        print(case, {k: round(v, 6) if isinstance(v, float) else v for k, v in PUBCASE[case].items})
        for wl in WL:
            b = evaluate(BASE, wl, case, detail=True); best = dict(BASE, mem="Gen-2|ceiling/P", omtune="tuned", m=4, tim="tuned", xchip=1, brains=1, core=1, route="tuned")
            h = evaluate(best, wl, case, detail=True); print(" ", wl, "base tps %.4g P %.0f Tj %.1f f %.3f uc %.2f ub %.2f | the tps %.4g (x%.3f) P %.0f f %.3f Tj %.1f" % (b["tps"], b["P"], b["Tj"], b["f"], b["uc"], b["ub"], h["tps"], h["tps"] / b["tps"], h["P"], h["f"], h["Tj"]))
    t = time.time; n = 0
    for p in itertools.islice(itertools.product(*[v for _, v in SPACE]), 2000): Jp(p, "decode-70B-b256-8k", "mid"); n += 1
    print("per eval s", (time.time - t) / n)
