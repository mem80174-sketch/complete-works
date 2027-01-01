#!/usr/bin/env python3
# PRIVATE - TRADE SECRET - sole inventor the project. Keep inside trade-secrets-private only.
# ACIS-147 private and sealed all-against-all overhaul combine, Dec 11, 2026. Simulation only.
# Deterministic: fixed seeds, no clock reads, sorted JSON. Tags: PUBLISHED / MODELED / DERIVED / ASSUMED.
import json, math, sys, hashlib
import numpy as np
from scipy.stats import norm

V4DIR = "/workspace/legal/trade-secrets-private/SYLDRUN-V4-CEILING-DEC11/sims/SYLDRUN_V4_CEILING.json"
R = {}
def sig(x):
    return float(x)

# ---------------- constants ----------------
G = 6.67430e-11          # PUBLISHED CODATA 2018
C0 = 299792458.0         # PUBLISHED exact
MU0 = 1.25663706212e-6   # PUBLISHED CODATA 2018
PHI = (1 + 5 ** 0.5) / 2 # DERIVED
GOLDEN_ANGLE = 2 * math.pi * (1 - 1 / PHI)  # DERIVED rad
RHOS = [0.02, 0.05, 0.10]
CLASSES = ["K1", "K2", "K3", "K4", "K5"]
# V4 mid-detect (0.5) residual miss, from SYLDRUN-V4-CEILING-DEC11/SUMMARY.md [MODELED prior run]
V4 = {
 "K1": [0.00335, 0.00648, 0.013965],
 "K2": [0.01715, 0.02524, 0.040675],
 "K3": [0.00551, 0.00934, 0.01818],
 "K4": [0.008785, 0.01433, 0.026365],
 "K5": [0.00684491, 0.00928457, 0.0138348],
}
# read-only cross-check that each baseline value is printed in the V4 JSON
try:
    import re
    v4txt = open(V4DIR).read()
    nums = [float(z) for z in re.findall(r"-?\d+\.\d+(?:[eE]-?\d+)?", v4txt)]
    arr = np.array(nums)
    found = {k: [bool(np.any(np.abs(arr - v) <= 1e-9 * max(1.0, abs(v)) + 5e-10)) for v in V4[k]] for k in V4}
except Exception as e:
    found = {"error": str(e)}
import csv
V4CSV = "/workspace/legal/trade-secrets-private/SYLDRUN-V4-CEILING-DEC11/sims/V1_V2_V3_V4_RESIDUAL_MISS.csv"
V4LVL = {}
with open(V4CSV) as fh:
    for row in csv.DictReader(fh):
        k = row["class"].split()[0]
        V4LVL.setdefault(row["detect"], {})[k] = [float(row["V4_with_K5_stage_mid_triad_decoy_rho%s" % x]) for x in ["0.02", "0.05", "0.10"]]
found = {k: [abs(V4LVL["mid"][k][i] - V4[k][i]) < 1e-12 for i in range(3)] for k in V4}
R["_baseline_check"] = {"v4_csv_read_only": V4CSV, "v4_by_detect_level_MODELED_prior": V4LVL, "v4_json": V4DIR, "values_found_in_v4_json": found,
  "v4_all5_sum_rho005_prior": 0.0646746}

def tags(**kw):
    return kw

# ================= A. SYLDRUN V4-PLUS =================
A = {}
# ---- A1 egg-pod shaft vs sliding cube ----
a1 = {}
cube_edge = 3.0          # ASSUMED m
cube_seam = 12 * cube_edge   # DERIVED m of moving edge seam per room
port_d = 1.0             # ASSUMED m docking port diameter
port_seam = math.pi * port_d # DERIVED
ratio = cube_seam / port_seam
a1["seam_length_m"] = {"sliding_cube_ASSUMED_3m_room": cube_seam, "egg_single_circular_port": port_seam,
    "ratio_DERIVED": ratio, "leak_advantage_same_seal_quality_dB_DERIVED": 10 * math.log10(ratio)}
slot = {}
for f in [1e9, 1e10]:
    lam = C0 / f
    row = {}
    for name, L in [("sliding_gap_25mm_ASSUMED", 0.025), ("brush_gap_10mm_ASSUMED", 0.010), ("knife_edge_gap_2mm_ASSUMED", 0.002), ("knife_edge_gap_0p5mm_ASSUMED", 0.0005)]:
        se = 20 * math.log10(lam / (2 * L)) if L < lam / 2 else 0.0
        row[name] = max(se, 0.0)
    slot["%g_Hz" % f] = row
a1["single_slot_SE_dB_MODELED_rule_20log_lambda_over_2L"] = slot
# crossings / contact events: 3x3x3 sliding puzzle vs double helix
rng = np.random.default_rng(41)
def cube_contacts(days=365, moves_per_day=24, occupied=26):
    # 27 cells, one empty; each move slides a neighbour into the empty cell; count new adjacency pairs between occupied pods
    pos = list(range(27))  # pod i at cell pos[i]; pod 26 is the hole
    def coords(c): return (c % 3, (c // 3) % 3, c // 9)
    def adj(a, b):
        x1, y1, z1 = coords(a); x2, y2, z2 = coords(b)
        return abs(x1 - x2) + abs(y1 - y2) + abs(z1 - z2) == 1
    met = set()
    moving_contacts = 0
    for d in range(days):
        for m in range(moves_per_day):
            hole = pos[26]
            nb = [i for i in range(26) if adj(pos[i], hole)]
            p = nb[int(rng.integers(len(nb)))]
            pos[p], pos[26] = pos[26], pos[p]
            for j in range(26):
                if j != p and adj(pos[p], pos[j]):
                    moving_contacts += 1
                    met.add((min(p, j), max(p, j)))
    return len(met), moving_contacts
pairs_met, moving_contacts = cube_contacts()
a1["contact_model_MODELED"] = {
  "sliding_cube_3x3x3_one_hole_24_moves_per_day_365_days": {"distinct_pod_pairs_ever_adjacent": pairs_met,
      "of_possible_pairs": 26 * 25 // 2, "moving_seam_contact_events": moving_contacts},
  "double_helix_one_way_A_down_B_up": {"distinct_pod_pairs_ever_adjacent": 0, "crossings": 0,
      "note": "by construction: one-way non-crossing paths; pods only meet a single dock port"}}
# path-mapping entropy: helix order fixed, chaos-keyed dwell per pod; attacker must guess which pod is at which dock in a slot
for n in [8, 13, 21]:
    a1.setdefault("dock_guess_entropy_bits_DERIVED", {})["%d_pods" % n] = {
      "fixed_order_no_key": 0.0, "chaos_keyed_dwell_uniform_over_pods": math.log2(n),
      "chaos_keyed_full_permutation_per_cycle": math.log2(math.factorial(n))}
# internal non-crossing paths crosstalk: coupled microstrip proxy NEXT ~ 1/(1+(D/H)^2)
xt = {}
for dh in [1, 2, 4, 10, 20]:
    xt["D_over_H_%d" % dh] = 20 * math.log10(1 / (1 + dh ** 2))
a1["inout_trace_crosstalk_dB_MODELED_proxy_1_over_1_plus_DH2"] = xt
a1["inout_isolation_gain_shared_run_DH1_to_helix_lanes_DH10_dB_DERIVED"] = xt["D_over_H_1"] - xt["D_over_H_10"]
A["A1_egg_pod_shaft_and_inner_helix"] = a1

# ---- A2 shells, shielding, noise, gravity ----
a2 = {}
mats = {  # sigma S/m, mu_r, thickness m
 "mu_metal": (1.6e6, 20000.0, 0.001),   # ASSUMED sigma and effective mu_r; t ASSUMED
 "copper": (5.96e7, 1.0, 0.003),        # PUBLISHED sigma (room temp); t ASSUMED
 "steel": (6.0e6, 100.0, 0.010),        # ASSUMED
}
absb = {}
for f in [50.0, 1e3, 1e6, 1e9]:
    row = {}; tot = 0.0
    for k, (s, mr, t) in mats.items():
        delta = math.sqrt(2 / (2 * math.pi * f * MU0 * mr * s))
        a = 8.686 * t / delta
        row[k + "_skin_depth_m"] = delta; row[k + "_absorption_dB"] = a; tot += a
    row["sum_absorption_dB"] = tot
    absb["%g_Hz" % f] = row
a2["material_absorption_MODELED"] = absb
# low-frequency magnetic, spherical shells: S = 1 + (2/3) mu_r t / R ; two shells S1 + S2 + S1 S2 (1 - (Ri/Ro)^3) + 1
mag = {}
for Rr in [1.0, 2.0]:
    S1 = 1 + (2 / 3) * 20000 * 0.001 / Rr
    Ro = Rr + 0.05
    S2 = 1 + (2 / 3) * 100 * 0.010 / Ro
    Stot = 1 + (S1 - 1) + (S2 - 1) + (S1 - 1) * (S2 - 1) * (1 - (Rr / Ro) ** 3)
    mag["room_radius_%gm" % Rr] = {"mu_metal_shell_S": S1, "steel_shell_S": S2, "two_shell_S": Stot,
        "two_shell_dB": 20 * math.log10(Stot)}
a2["low_freq_magnetic_sphere_MODELED"] = mag
# acoustic mass law and seismic isolation
ml = {}
for f in [63, 125, 250, 1000]:
    m2 = 2400 * 0.3
    ml["%d_Hz" % f] = 20 * math.log10(m2 * f) - 47
a2["concrete_300mm_mass_law_TL_dB_MODELED"] = ml
iso = {}
for fn in [1.0, 2.0]:
    for z in [0.05, 0.1]:
        for f in [10.0, 50.0]:
            r = f / fn
            T = math.sqrt((1 + (2 * z * r) ** 2) / ((1 - r * r) ** 2 + (2 * z * r) ** 2))
            iso["fn%g_zeta%g_f%g" % (fn, z, f)] = {"transmissibility": T, "dB": 20 * math.log10(T)}
a2["floating_mount_transmissibility_MODELED"] = iso
# room modes: cube degeneracy vs asymmetric ovoid
c_air = 343.0  # ASSUMED m/s at about 20 C
L = 3.0
freqs = {}
for l in range(0, 8):
    for m in range(0, 8):
        for n in range(0, 8):
            if l + m + n == 0: continue
            fr = c_air / 2 * math.sqrt((l / L) ** 2 + (m / L) ** 2 + (n / L) ** 2)
            if fr <= 200:
                key = round(fr, 9)
                freqs[key] = freqs.get(key, 0) + 1
nmodes = sum(freqs.values()); nfreq = len(freqs)
a2["room_modes_below_200Hz_MODELED"] = {"cube_3m_modes": nmodes, "cube_distinct_frequencies": nfreq,
   "cube_mean_degeneracy": nmodes / nfreq,
   "sphere_note": "perfect sphere modes carry (2l+1)-fold degeneracy and focus sound at the centre",
   "ovoid_egg_note": "asymmetric ovoid breaks degeneracy (generic shape: degeneracy 1); Weyl count is set by volume, not shape"}
# noise injection: integration time multipliers
ni = {}
for inj_db in [10, 20, 30]:
    k = 1 + 10 ** (inj_db / 10)
    ni["inject_%ddB_over_floor" % inj_db] = {"matched_filter_time_multiplier_DERIVED": k,
        "energy_detector_time_multiplier_DERIVED": k * k}
a2["noise_injection_MODELED"] = ni
# gravity: pod moves 30 m -> 50 m depth below a surface gravimeter directly above
m_pod = 2000.0  # ASSUMED kg loaded egg pod
z1, z2 = 30.0, 50.0
dg_single = G * m_pod * (1 / z1 ** 2 - 1 / z2 ** 2)
zs = np.linspace(z1, z2, 2001)
counter = G * m_pod * (1 / zs ** 2 + 1 / (z1 + z2 - zs) ** 2)
dg_counter_peak = float(np.max(np.abs(counter - counter[0])))
a2["gravity_MODELED"] = {"pod_mass_kg_ASSUMED": m_pod, "uncountered_delta_g_m_s2": dg_single,
  "counterbalanced_helix_peak_delta_g_m_s2": dg_counter_peak,
  "counterbalance_gain_DERIVED": dg_single / dg_counter_peak,
  "counterbalanced_start_vs_end_delta_g": float(counter[-1] - counter[0]),
  "field_gravimeter_threshold_ASSUMED_m_s2": 1e-8, "lab_superconducting_threshold_ASSUMED_m_s2": 1e-11,
  "note": "no gravity shield exists; shell theorem: total site mass is always visible from outside; only redistribution can be kept flat"}
A["A2_egg_chamber_shield_noise_gravity"] = a2

# ---- A3 runtime defenses ----
a3 = {}
# check schedules vs a learning attacker
def schedule(kind, n, rng):
    if kind == "periodic":
        return np.full(n, 1.0)
    if kind == "golden_sturmian":
        s = np.floor((np.arange(1, n + 1) + 1) / PHI) - np.floor(np.arange(1, n + 1) / PHI)
        return np.where(s > 0.5, 1.0 / PHI * 1.0, 1.0) * 1.0 + 0.0  # short 0.618, long 1.0
    if kind == "logistic_chaos_keyed":
        x = 0.3141592653; out = np.empty(n)
        key = 0.7071067811
        for i in range(n):
            x = 3.99 * x * (1 - x)
            y = (x + key * i * 0.6180339887) % 1.0  # key-mixed, attacker does not hold key
            out[i] = 0.5 + y
        return out
    if kind == "logistic_chaos_keyed_exponential":
        x = 0.3141592653; out = np.empty(n); key = 0.7071067811
        for i in range(n):
            x = 3.99 * x * (1 - x)
            y = (x + key * i * 0.6180339887) % 1.0
            out[i] = -math.log(1 - y * 0.999999)
        return out
    if kind == "poisson":
        return rng.exponential(1.0, n)
def evasion(intervals, w, k=2, bins=8):
    # attacker learns P(next interval | last k quantised intervals) from first half, attacks in second half:
    # starts right after a check, needs w time units with no check -> succeeds if next interval > w
    q = np.minimum((intervals / (intervals.max() + 1e-12) * bins).astype(int), bins - 1)
    half = len(intervals) // 2
    table = {}
    for i in range(k, half):
        key = tuple(q[i - k:i]); table.setdefault(key, []).append(intervals[i] > w)
    succ = 0; tries = 0
    for i in range(half + k, len(intervals)):
        key = tuple(q[i - k:i])
        hist = table.get(key)
        p = (sum(hist) / len(hist)) if hist else 0.0
        if p >= 0.5:  # attacker only fires when model says likely clear
            tries += 1; succ += int(intervals[i] > w)
    return {"fire_rate": tries / (len(intervals) - half - k), "success_given_fire": (succ / tries) if tries else 0.0}
rng2 = np.random.default_rng(4141)
sched = {}
for kind in ["periodic", "golden_sturmian", "logistic_chaos_keyed", "logistic_chaos_keyed_exponential", "poisson"]:
    iv = schedule(kind, 40000, rng2)
    iv = iv / iv.mean()  # same mean check rate
    row = {}
    for w in [0.3, 0.5, 0.8]:
        e = evasion(iv, w); e["overall_evasion"] = e["fire_rate"] * e["success_given_fire"]
        e["min_gap_over_mean"] = float(iv.min()); row["w_%g" % w] = e
    sched[kind] = row
a3["check_schedule_vs_learning_attacker_MODELED"] = sched
# N-up / M-down adaptive check-rate staircase over a 5-attempt campaign
def staircase(nup, mdown, attempts=5, trials=20000, base=0.3, levels=(1, 2, 4, 8), seed=42):
    r = np.random.default_rng(seed); caught = 0
    for t in range(trials):
        lvl = 0; up = 0; down = 0; det = False
        for a in range(attempts):
            q = 1 - (1 - base) ** levels[lvl]   # catch prob at this rate level
            anomaly = r.random() < 0.5          # ASSUMED share of attempts leaving a sub-threshold anomaly
            if r.random() < q:
                det = True; break
            if anomaly:
                up += 1; down = 0
                if up >= nup: lvl = min(lvl + 1, len(levels) - 1); up = 0
            else:
                down += 1; up = 0
                if down >= mdown: lvl = max(lvl - 1, 0); down = 0
        caught += det
    return 1 - caught / trials
stair = {"fixed_rate": staircase(10 ** 9, 10 ** 9)}
for nu, md in [(1, 1), (2, 1), (1, 2), (3, 1), (2, 2)]:
    stair["%d_up_%d_down" % (nu, md)] = staircase(nu, md)
a3["staircase_campaign_miss_MODELED_base_catch_0p3_ASSUMED"] = stair
# piezo micro-dither vs laser fault injection
lfi = {}
for spot in [1.0, 3.0, 5.0]:          # um ASSUMED
    for amp in [0.0, 5.0, 10.0, 25.0]:  # um ASSUMED half-range
        tgt = 2.0                      # um ASSUMED sensitive cell
        p_hit = 1.0 if amp == 0 else min(1.0, ((tgt + spot) / (2 * amp)) ** 2)
        p_det_shot = 0.01             # ASSUMED per stray shot caught by size-band/light sensors
        p_win = p_hit / (p_hit + (1 - p_hit) * p_det_shot)
        lfi["spot%gum_amp%gum" % (spot, amp)] = {"p_hit_per_shot": p_hit, "shots_expected": 1 / p_hit,
            "p_success_before_detection": p_win}
a3["lfi_dither_MODELED"] = lfi
acc = {}
for f in [100.0, 1000.0, 10000.0]:
    for amp in [5e-6, 10e-6, 25e-6]:
        acc["f%g_amp%gum" % (f, amp * 1e6)] = {"peak_accel_m_s2": (2 * math.pi * f) ** 2 * amp,
            "in_g_DERIVED_g9p80665": (2 * math.pi * f) ** 2 * amp / 9.80665}
a3["dither_peak_acceleration_DERIVED"] = acc
# reverse prism 9-into-1 tamper trigger
rp = {}
def pd(snr, pfa):
    thr = norm.isf(pfa); return float(norm.sf(thr - snr))
for snr in [6.0, 20.0, 1000.0]:
    tau = 0.81  # ASSUMED funnel throughput (0.9 per pass, 2 passes)
    rp["snr_%g" % snr] = {
      "nine_separate_detectors_pd_total_pfa_1e-9": pd(snr, 1e-9 / 9),
      "funnel_ideal_same_detector_pd": pd(snr * tau, 1e-9),
      "funnel_etendue_matched_9x_area_noise_x3_pd": pd(snr * tau / 3, 1e-9)}
rp["power_mW_ASSUMED_2mW_per_channel"] = {"nine_channels": 18.0, "one_funnel_channel": 2.0, "ratio": 9.0}
rp["public_062_watch_power_mW_MODELED_public"] = {"before": 618.75, "after": 138.75, "ratio_DERIVED": 618.75 / 138.75}
a3["reverse_prism_trigger_MODELED"] = rp
# firmware / RoT / key lifecycle
fw = {}
for pk in [0.01, 0.05, 0.10]:  # ASSUMED annual signing-key compromise prob
    row = {}
    for T in [365.0, 90.0, 30.0, 7.0]:
        exp_days = pk * (T / 2 if T < 365 else 365 / 2)  # uniform compromise time, usable until next rotation
        row["rotate_%gd" % T] = exp_days
    fw["p_compromise_%g" % pk] = row
a3["key_exposure_expected_usable_days_per_year_DERIVED"] = fw
zt = {}
for tz in [1e-6, 1e-5, 1e-4]:      # ASSUMED zeroize time s
    for pdet in [0.5, 0.9, 0.99]:  # tamper detect
        t_read = 1e-3                # ASSUMED attacker key extraction time after breach
        zt["tz%g_pdet%g" % (tz, pdet)] = (1 - pdet) + pdet * (1.0 if t_read < tz else 0.0)
a3["key_extraction_prob_after_breach_DERIVED"] = zt
a3["measured_boot_persistence_ASSUMED"] = {"without": 1.0, "with_bypass_prob": 0.01, "gain": 100.0}
A["A3_runtime_defenses"] = a3

# ---- A4 operations: insider MC + screening ----
a4 = {}
def insider(mode, years=1, trials=4000, p_corr=0.02, p_cbl=0.10, r=0.02, E=10, seed=7):
    rr = np.random.default_rng(seed); hits = 0
    for t in range(trials):
        if mode == "resident":
            n = 12
            corr = rr.random(n) < p_corr; cbl = (rr.random(n) < p_cbl) & ~corr
            hit_flag = False
            # partner pairs fixed (0-1, 2-3, ...), common-space exposure 0.1 per day to everyone else ASSUMED
            for d in range(365 * years):
                for i in np.nonzero(corr)[0]:
                    for j in np.nonzero(cbl)[0]:
                        expo = 1.0 if (i // 2 == j // 2) else 0.1
                        shared = min(1.0, (d + 1) * expo / E)
                        if rr.random() < r * shared * expo:
                            hit_flag = True; break
                    if hit_flag: break
                if hit_flag: break
            hits += hit_flag
        else:
            pool = 300; corr = rr.random(pool) < p_corr; cbl = (rr.random(pool) < p_cbl) & ~corr
            seen = {}
            hit_flag = False
            for wk in range(52 * years):
                crew = rr.choice(pool, 12, replace=False)
                pairs = [(crew[2 * k], crew[2 * k + 1]) for k in range(6)]
                for a, b in pairs:
                    key = (min(a, b), max(a, b))
                    if mode == "rotation_zero_repeat" and key in seen:
                        continue  # scheduler would re-pair; treated as no shared shifts
                    prev = seen.get(key, 0)
                    for d in range(5):
                        s = prev + d + 1
                        for x, y in [(a, b), (b, a)]:
                            if corr[x] and cbl[y] and rr.random() < r * min(1.0, s / E):
                                hit_flag = True
                    seen[key] = prev + 5
                    if hit_flag: break
                if hit_flag: break
            hits += hit_flag
    return hits / trials
ins = {}
for pc in [0.01, 0.02, 0.05]:
    ins["p_corrupt_%g" % pc] = {m: insider(m, p_corr=pc) for m in ["resident", "rotation_random_repeat", "rotation_zero_repeat"]}
a4["insider_collusion_prob_1yr_MODELED_assumed_r0p02_E10_corruptible0p1"] = ins
# screening stack copula miss
threats = ["metal_tool", "small_electronics", "conductive_thread", "liquid", "memory_card"]
mods = {  # ASSUMED detect probs
 "mmwave":       [0.95, 0.85, 0.30, 0.60, 0.40],
 "thz_backscatter": [0.90, 0.85, 0.50, 0.70, 0.60],
 "magnetometer": [0.90, 0.60, 0.40, 0.00, 0.20],
 "dielectric":   [0.30, 0.50, 0.60, 0.85, 0.30],
 "gown_weight_uv": [0.20, 0.30, 0.90, 0.80, 0.30],
}
def joint_miss(miss_list, rho, nodes=120):
    ms = [m for m in miss_list if m < 1.0]
    if not ms: return 1.0
    x, w = np.polynomial.hermite_e.hermegauss(nodes)
    w = w / w.sum()
    a = np.array([norm.isf(m) for m in ms])  # miss iff Z > a
    s = math.sqrt(rho); c = math.sqrt(1 - rho)
    tot = 0.0
    for xi, wi in zip(x, w):
        tot += wi * np.prod(norm.sf((a - s * xi) / c))
    return float(tot)
scr = {}
for rho in [0.05, 0.30]:
    for stack in [["mmwave"], ["mmwave", "thz_backscatter", "magnetometer", "dielectric"], list(mods.keys())]:
        nm = "+".join(stack)
        scr["rho%g|%s" % (rho, nm)] = {threats[i]: joint_miss([1 - mods[mo][i] for mo in stack], rho) for i in range(5)}
a4["screening_miss_MODELED_detect_probs_ASSUMED"] = scr
A["A4_operations"] = a4

# ---- A5 V4-plus copula: V4 block + new layers ----
NEW = {  # weights ASSUMED, same convention as V4: catch = w * d
 "L11_FW_ROT_MEASURED_BOOT_KEYS": [0.5, 0.0, 1.0, 0.5, 0.0],
 "L12_SIZE_BAND_MULTI_OBSERVER_LOGS": [0.5, 0.5, 0.5, 1.0, 0.0],
 "L13_NUP_MDOWN_CHAOS_CHECKS": [0.5, 0.5, 0.5, 0.5, 0.0],
 "L14_DITHER_PRISM_ZEROIZE": [0.0, 0.0, 0.5, 1.0, 0.0],
 "L15_EGG_SHELL_NOISE_HELIX_SHAFT": [0.0, 0.0, 0.0, 1.0, 0.5],
 "L16_SCREEN_GOWN_ROTATION_ISOLATION": [1.0, 0.5, 0.5, 0.0, 0.5],
}
a5 = {"weights_ASSUMED": NEW, "method": "Gaussian equicorrelation copula, V4 residual as one correlated block layer plus new layers; Gauss-Hermite 120 nodes (deterministic)"}
for d, lvl in [(0.3, "low"), (0.5, "mid"), (0.7, "high")]:
    tab = {}
    for ri, rho in enumerate(RHOS):
        row = {}
        for ci, k in enumerate(CLASSES):
            base = V4LVL[lvl][k][ri]
            misses = [base] + [1 - NEW[l][ci] * d for l in NEW]
            v = joint_miss(misses, rho)
            row[k] = {"v4": base, "v4_plus": v, "gain_x": base / v}
        row["all5_sum_v4"] = sum(V4LVL[lvl][k][ri] for k in CLASSES)
        row["all5_sum_v4_plus"] = sum(row[k]["v4_plus"] for k in CLASSES)
        row["all5_gain_x"] = row["all5_sum_v4"] / row["all5_sum_v4_plus"]
        tab["rho_%g" % rho] = row
    a5["new_layer_detect_%g" % d] = tab
# stress: rho 0.30 everywhere
st = {}
for ci, k in enumerate(CLASSES):
    misses = [V4[k][1]] + [1 - NEW[l][ci] * 0.5 for l in NEW]
    st[k] = joint_miss(misses, 0.30)
a5["stress_rho0p30_v4_block_at_rho0p05_value"] = st
# knock-out: drop each new layer at mid
ko = {}
for drop in NEW:
    tot = 0.0
    for ci, k in enumerate(CLASSES):
        misses = [V4[k][1]] + [1 - NEW[l][ci] * 0.5 for l in NEW if l != drop]
        tot += joint_miss(misses, 0.05)
    ko[drop] = tot
a5["knockout_all5_sum_rho0p05_mid"] = ko
A["A5_v4_plus_copula"] = a5

# ---- A6 cross with public breakthroughs ----
a6 = {}
# 041 bus as side-channel filter: divider Zc/(Rs+Zc), Zc floors at ESR
C = 3000.0; esr_dc = 0.29e-3; esr_1k = 0.24e-3   # PUBLISHED Maxwell BCAP3000 datasheet
pw = {}
for Rs in [0.005, 0.010, 0.050]:   # ASSUMED source/line resistance ohm
    row = {}
    for f in [1.0, 100.0, 1000.0, 100000.0]:
        esr = esr_1k if f >= 1000 else esr_dc
        Zc = complex(esr, -1 / (2 * math.pi * f * C))
        H = abs(Zc / (Rs + Zc))
        row["%g_Hz_dB" % f] = 20 * math.log10(H)
    row["esr_floor_dB_1kHz_DERIVED"] = 20 * math.log10(esr_1k / (Rs + esr_1k))
    pw["Rs_%gohm" % Rs] = row
a6["power_rail_signature_attenuation_041_MODELED"] = pw
# optical gate stack: 063 isolator tandem + dark trap, 044 cascade stages
og = {}
for stages in [0, 1, 2, 3, 6]:
    ext = 55.0 + 30.0 * stages     # PUBLISHED 55 dB tandem isolator listing, 30 dB per TFLN stage
    il = 1.3 * stages              # PUBLISHED 1.3 dB per stage
    og["isolator55_plus_%d_gate_stages" % stages] = {"reverse_extinction_dB": ext, "forward_loss_dB": il,
        "forward_kept": 10 ** (-il / 10)}
og["dark_trap_5_bounce_mid_dB_public_MODELED"] = 84.9485
a6["one_way_optical_gate_stack_DERIVED"] = og
# 062 dual triad applied to verifier triad availability
p_eye = [0.99, 0.999]
dt = {}
for p in p_eye:
    one = 1 - (1 - p) ** 1
    triad_2of3 = 3 * p ** 2 * (1 - p) + p ** 3
    dual = 1 - (1 - triad_2of3) ** 2
    dt["unit_avail_%g" % p] = {"single": one, "triad_2of3": triad_2of3, "dual_triad_3plus3": dual}
a6["dual_triad_verifier_availability_DERIVED_independent_units_ASSUMED"] = dt
a6["public_bars_used"] = {"050_pue_best_mid_worst_MODELED_public": [1.04355, 1.10043, 1.23726],
    "041_battery_joule_heat_share_MODELED_public": [0.025447, 0.144654],
    "062_one_triad_lost_still_seeing_MODELED_public": 0.9983}
A["A6_cross_public"] = a6
R["A_syldrun_v4_plus"] = A

# ================= B. VAULTED 056 =================
B = {}
def disk_peak(pts, Rd=10e-3, q=1.0, k=1000.0, t=1e-3, r0=0.25e-3):
    pts = np.asarray(pts)
    T = np.zeros(len(pts))
    for j, x0 in enumerate(pts):
        n0 = np.linalg.norm(x0)
        for i, x in enumerate(pts):
            d = np.linalg.norm(x - x0) if i != j else r0
            if n0 < 1e-12:
                g = math.log(Rd / max(np.linalg.norm(x) if i != j else r0, 1e-12))
            else:
                xs = Rd ** 2 * x0 / n0 ** 2
                xe = x if i != j else x0 + np.array([r0, 0.0])
                g = math.log(n0 * np.linalg.norm(xe - xs) / (Rd * d))
            T[i] += q * g / (2 * math.pi * k * t)
    return float(T.max()), float(T.std())
N = 21; Rd = 10e-3
def vogel(c):
    n = np.arange(N) + 0.5
    r = c * Rd * np.sqrt(n / N); th = n * GOLDEN_ANGLE
    return np.c_[r * np.cos(th), r * np.sin(th)]
def grid_layout():
    s = Rd * 2 / 5.6
    pts = [(x * s, y * s) for x in range(-3, 4) for y in range(-3, 4) if (x * s) ** 2 + (y * s) ** 2 < (0.85 * Rd) ** 2]
    pts.sort(key=lambda p: (p[0] ** 2 + p[1] ** 2, p[0], p[1]))
    return np.array(pts[:N])
def chaos_layout():
    x = 0.41; pts = []
    while len(pts) < N:
        x = 3.99 * x * (1 - x); a = x; x = 3.99 * x * (1 - x); b = x
        p = ((2 * a - 1) * 0.85 * Rd, (2 * b - 1) * 0.85 * Rd)
        if p[0] ** 2 + p[1] ** 2 < (0.85 * Rd) ** 2: pts.append(p)
    return np.array(pts)
rngB = np.random.default_rng(56)
def random_layout():
    pts = []
    while len(pts) < N:
        p = rngB.uniform(-0.85 * Rd, 0.85 * Rd, 2)
        if p @ p < (0.85 * Rd) ** 2: pts.append(p)
    return np.array(pts)
lay = {}
gl = grid_layout()
lay["square_grid"] = disk_peak(gl)
lay["random_seed56"] = disk_peak(random_layout())
lay["logistic_chaos_positions"] = disk_peak(chaos_layout())
lay["vogel_golden_c0p85"] = disk_peak(vogel(0.85))
# tune c: plain grid search vs logistic-chaos search, same budget 60 evals
cs = np.linspace(0.30, 0.98, 60)
gs = min((disk_peak(vogel(c))[0], float(c)) for c in cs)
x = 0.123; best = (1e9, 0)
for i in range(60):
    x = 3.99 * x * (1 - x); c = 0.30 + 0.68 * x
    v = disk_peak(vogel(c))[0]
    if v < best[0]: best = (v, c)
# local refine around best
c0 = best[1]
for c in np.linspace(c0 - 0.01, c0 + 0.01, 21):
    v = disk_peak(vogel(c))[0]
    if v < best[0]: best = (v, float(c))
lay["vogel_golden_grid_search_60"] = {"peak": gs[0], "c": gs[1]}
lay["vogel_golden_chaos_search_60_plus_refine"] = {"peak": best[0], "c": best[1]}
B["layout_peak_and_std_K_per_W_each_k1000_t1mm_R10mm_N21_MODELED"] = lay
base_peak = lay["square_grid"][0]
B["golden_tuned_vs_grid_peak_ratio_DERIVED"] = base_peak / best[0]
mat = {"copper_401_PUBLISHED": 401.0, "BAs_900": 900.0, "BAs_1000": 1000.0, "BAs_1300": 1300.0}
B["material_x_geometry_peak_K_per_W_MODELED"] = {k: {"grid": base_peak * 1000.0 / v, "golden_tuned": best[0] * 1000.0 / v} for k, v in mat.items()}
B["combined_gain_copper_grid_to_BAs1300_golden_DERIVED"] = (base_peak * 1000 / 401) / (best[0] * 1000 / 1300)
# double-helix counterflow coolant: surface coolant-temperature nonuniformity
ch = {}
for imb in [0.0, 0.05, 0.10]:
    s = np.linspace(0, 1, 1001)
    fa = 0.5 * (1 + imb); fb = 0.5 * (1 - imb)
    Ta = s * (0.5 / fa); Tb = (1 - s) * (0.5 / fb)   # each stream picks up half the heat ASSUMED; rise per unit flow
    avg = (Ta + Tb) / 2  # equal film coefficients ASSUMED: wall sees mean of the two stream temperatures
    ch["imbalance_%g" % imb] = {"single_pass_nonuniformity_of_rise": 1.0,
        "double_helix_counterflow_nonuniformity": float(avg.max() - avg.min())}
B["coolant_nonuniformity_fraction_of_total_rise_MODELED"] = ch
# TEG and Carnot
teg = {}
for Th, zt, prior in [(350, 0.5, 0.015422), (400, 1.0, 0.047848), (500, 1.5, 0.106575)]:
    Tc = 300.0; car = 1 - Tc / Th
    eta = car * (math.sqrt(1 + zt) - 1) / (math.sqrt(1 + zt) + Tc / Th)
    teg["Th%d_ZT%g" % (Th, zt)] = {"carnot": car, "teg": eta, "prior_BA_TEG": prior, "share_of_carnot": eta / car}
B["teg_vs_carnot_DERIVED"] = teg
B["peak_shave_041_note"] = "store sizes the converter to average heat, not peak; same rule as public Vision 617.158 -> 271.972 mW supply rating"
R["B_vaulted_056"] = B

# ================= C. SMALL-UNIT ENERGY-ONLY (generic sealed heat source, no nuclear figures) =================
Cc = {}
conv = {}
for Th in [600.0, 800.0, 1000.0]:
    Tc = 300.0; car = 1 - Tc / Th
    row = {"carnot": car}
    for zt in [1.0, 1.5, 2.0]:
        row["teg_ZT%g" % zt] = car * (math.sqrt(1 + zt) - 1) / (math.sqrt(1 + zt) + Tc / Th)
    conv["Th_%gK" % Th] = row
conv["tpv_record_PUBLISHED_LaPotin2022"] = {"eff": 0.411, "plus_minus": 0.01, "emitter_C": 2400, "W_cm2": 2.39}
Cc["conversion_limits_DERIVED"] = conv
# 049 optical through-wall link (no wire penetrations)
lk = {}
for eff in [0.471276, 0.556367]:   # public MODELED link range
    for Pdel in [1.0, 10.0, 100.0]:
        area = Pdel / 21.0          # PUBLISHED 21 W/cm2 converter bar
        lk["link%g_P%gW" % (eff, Pdel)] = {"electric_in_W": Pdel / eff, "converter_cm2": area,
            "converter_heat_W": area * 10.5789}
Cc["optical_through_wall_049_MODELED"] = lk
# double-helix counterflow HX length gain and effectiveness
hx = {}
for r_h, p in [(0.1, 0.05), (0.1, 0.1), (0.05, 0.05)]:
    Lratio = math.sqrt((2 * math.pi * r_h) ** 2 + p ** 2) / p
    for ntu0 in [0.5, 1.0]:
        ntu = ntu0 * Lratio
        hx["r%g_p%g_NTU0_%g" % (r_h, p, ntu0)] = {"length_ratio": Lratio,
            "straight_counterflow_eff": ntu0 / (1 + ntu0), "helix_counterflow_eff": ntu / (1 + ntu),
            "helix_parallel_eff": (1 - math.exp(-2 * ntu)) / 2}
Cc["double_helix_hx_Cr1_DERIVED"] = hx
# golden-angle staged add-on placement: max angular gap / ideal
ga = {}
for n in [3, 5, 8, 13, 21, 34]:
    ang = np.sort((np.arange(n) * GOLDEN_ANGLE) % (2 * math.pi))
    gaps = np.diff(np.r_[ang, ang[0] + 2 * math.pi])
    ga["n%d" % n] = {"max_gap_over_ideal": float(gaps.max() / (2 * math.pi / n)), "distinct_gaps": int(len(np.unique(np.round(gaps, 9))))}
Cc["golden_angle_staged_placement_DERIVED"] = ga
# barrier stack with common-cause beta
bs = {}
for p in [1e-3, 1e-2]:
    for beta in [0.0, 0.01, 0.1]:
        for nb in [2, 3]:
            bs["p%g_beta%g_n%d" % (p, beta, nb)] = beta * p + ((1 - beta) * p) ** nb
Cc["containment_barrier_all_fail_beta_factor_DERIVED_probs_ASSUMED"] = bs
Cc["suppressed_pairs"] = "ELEM-TRAP, ALCHEMY, NUC-43: safety partners only (walls, sensing, control, gates); capability pairs suppressed; no nuclear, blast or element-change numbers made"
R["C_energy_only"] = Cc

# ================= D. ALL-AGAINST-ALL MATRIX (coverage flags, not scores) =================
items = ["SYLDRUN_L1_L10", "SYLDRUN_L11_L16_NEW", "EGG_POD_SHAFT", "EGG_CHAMBER", "VAULT_056", "ENERGY_ONLY_UNIT", "ELEM_TRAP", "ALCHEMY", "NUC_43"]
mechs = ["chaos_logistic", "golden_ratio", "fibonacci", "double_helix", "reverse_prism", "dual_triad_3p3", "size_band", "nup_mdown", "micro_dither", "noise_injection", "firmware_rot", "p041", "p044", "p048", "p049", "p050", "p062", "p063", "p042_039"]
quant = {
 ("SYLDRUN_L11_L16_NEW", m) for m in ["chaos_logistic", "golden_ratio", "size_band", "nup_mdown", "micro_dither", "reverse_prism", "firmware_rot", "noise_injection"]}
quant |= {("EGG_POD_SHAFT", m) for m in ["double_helix", "chaos_logistic"]}
quant |= {("EGG_CHAMBER", m) for m in ["noise_injection", "chaos_logistic"]}
quant |= {("SYLDRUN_L1_L10", m) for m in ["p041", "p044", "p062", "p063", "dual_triad_3p3"]}
quant |= {("VAULT_056", m) for m in ["golden_ratio", "fibonacci", "chaos_logistic", "double_helix", "p041"]}
quant |= {("ENERGY_ONLY_UNIT", m) for m in ["p049", "double_helix", "golden_ratio", "fibonacci", "p041"]}
mat_out = {}; counts = {"quantified": 0, "applicable_unquantified": 0, "suppressed_safety": 0}
for it in items:
    for m in mechs:
        if it in ("ELEM_TRAP", "ALCHEMY", "NUC_43"):
            s = "suppressed_safety" if m not in ("firmware_rot", "size_band", "dual_triad_3p3", "p063") else "applicable_unquantified"
        else:
            s = "quantified" if (it, m) in quant else "applicable_unquantified"
        mat_out[it + "|" + m] = s; counts[s] += 1
R["D_matrix"] = {"cells": mat_out, "counts": counts, "items": len(items), "mechanisms": len(mechs)}

out = json.dumps(R, sort_keys=True, indent=1, default=float)
path = sys.argv[1] if len(sys.argv) > 1 else "results/private_all_against_all_overhaul.json"
open(path, "w").write(out)
print(hashlib.sha256(out.encode()).hexdigest())
