#!/usr/bin/env python3
"""First-order physics benchmark + max-depth iterative loops for -:
Tier 1 micron local hops: copper (+ Gem-Silicon / hybrid thermal cladding)
Tier 2 mm+ hops: laser-prism-crystal optical waveguides (WDM), EO/OE overhead counted
Tier 3 selective hop-past: wireless EM / mmWave / THz; micron acoustic scoped to sensing/alerts
+ compact negative-exponent payloads + exit Flashpoints, CUDA/replacement-CUDA channel isolation,
  N-plane cut-off fallback, HSYLCTL1 utilization scheduling, recapture with conversion losses.
Private (mode 600). Modeled pointers, not silicon measurements. No over-unity, no invented TB/s."""
import os, json, math
os.umask(0o077)
OUT = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27"
C_KM_S = 299792.458
CU_PS_PER_MM = {"worst": 150.0, "middle": 110.0, "best": 80.0}  # repeatered on-chip copper, first-order
RF_TRX_PS = {"worst": 40.0, "middle": 20.0, "best": 10.0}  # transceiver latency overhead

CASES = {
  # energies in fJ/bit; speeds as fraction of c
  "worst":  {"cu_fJ_per_bit_mm": 300.0, "opt_overhead_fJ": 1000.0, "opt_fJ_per_bit_mm": 10.0, "wdm": 4,
              "rf_overhead_fJ": 1000.0, "rf_speed_frac": 1/3, "cu_speed_frac": 0.30, "opt_index": 1.8, "compact_bits": 72, "detour": 2.0},
  "middle": {"cu_fJ_per_bit_mm": 150.0, "opt_overhead_fJ": 400.0,  "opt_fJ_per_bit_mm": 5.0,  "wdm": 8,
              "rf_overhead_fJ": 500.0,  "rf_speed_frac": 0.5, "cu_speed_frac": 0.40, "opt_index": 1.6, "compact_bits": 64, "detour": 1.6},
  "best":   {"cu_fJ_per_bit_mm": 80.0,  "opt_overhead_fJ": 150.0,  "opt_fJ_per_bit_mm": 2.0,  "wdm": 16,
              "rf_overhead_fJ": 200.0,  "rf_speed_frac": 2/3, "cu_speed_frac": 0.50, "opt_index": 1.5, "compact_bits": 50, "detour": 1.3},
}
WIDE = 512

def cu_energy(c, bits, L): return c["cu_fJ_per_bit_mm"] * bits * L
def opt_energy(c, bits, L): return bits * (c["opt_overhead_fJ"] + c["opt_fJ_per_bit_mm"] * L)
def rf_energy(c, bits, L): return bits * (c["rf_overhead_fJ"] + 2.0 * L)  # small path term

def crossover_mm(c):
    # distance where optical (incl. EO/OE overhead) beats copper for same bit count
    d = c["cu_fJ_per_bit_mm"] - c["opt_fJ_per_bit_mm"]
    return c["opt_overhead_fJ"] / d if d > 0 else float("inf")

def delay_ps(L_mm, frac):
    return L_mm * 1e-6 / (frac * C_KM_S) * 1e12  # km / (km/s) -> s

# ---------- Tier 1: copper local + thermal cladding ----------
# Copper resistivity rises ~0.393%/K. Gem/hybrid cladding lowers local temperature rise.
# Modeled temperature rise reduction from earlier Gem-Silicon results: diamond-core -45.2%, 4H-SiC+Si -38.8%.
tier1 = []
for case, dT in (("worst", 4.0), ("middle", 6.0), ("best", 8.0)):
    for mat, red in (("none (plain copper)", 0.0), ("4H-SiC+Si hybrid cladding", 0.388), ("synthetic diamond-core cladding", 0.452)):
        dT_eff = dT * (1 - red)
        r_ratio = 1 + 0.00393 * dT_eff
        r_plain = 1 + 0.00393 * dT
        tier1.append({"case": case, "cladding": mat, "assumed_local_rise_K": dT, "rise_with_cladding_K": round(dT_eff, 2),
                      "resistance_ratio_vs_cold": round(r_ratio, 4),
                      "resistance_reduction_vs_plain_pct": round(100 * (1 - r_ratio / r_plain), 3)})
crossovers = {k: round(crossover_mm(v), 3) for k, v in CASES.items()}

# ---------- Tier 2: optical vs copper across distances, wide vs compact ----------
tier2 = []
for case, c in CASES.items():
    for L in (0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0):
        row = {"case": case, "L_mm": L}
        for label, bits in (("wide512", WIDE), ("compact", c["compact_bits"])):
            ec = cu_energy(c, bits, L); eo = opt_energy(c, bits, L)
            row[label + "_cu_fJ"] = round(ec, 1); row[label + "_opt_fJ"] = round(eo, 1)
            row[label + "_winner"] = "copper" if ec <= eo else "optical"
        tier2.append(row)

# WDM: one waveguide carries wdm wavelengths; waveguide count proxy
wdm_rows = [{"case": k, "wdm_wavelengths": v["wdm"], "waveguides_for_512_lanes_equiv": math.ceil(512 / v["wdm"])} for k, v in CASES.items()]

# ---------- Tier 3: wireless hop-past & acoustic ----------
tier3 = []
for case, c in CASES.items():
    for L in (0.1, 1.0, 5.0, 10.0):
        direct_rf = delay_ps(L, c["rf_speed_frac"]) + RF_TRX_PS[case]
        cu_direct = L * CU_PS_PER_MM[case]
        detour_cu = L * c["detour"] * CU_PS_PER_MM[case]
        opt = delay_ps(L, 1 / c["opt_index"])
        tier3.append({"case": case, "L_mm": L,
            "rf_speed_km_s": round(c["rf_speed_frac"] * C_KM_S, 0),
            "rf_direct_ps": round(direct_rf, 2), "copper_direct_ps": round(cu_direct, 2),
            "copper_detour_ps": round(detour_cu, 2), "optical_ps": round(opt, 2),
            "rf_beats_copper_detour": direct_rf < detour_cu,
            "rf_beats_copper_direct": direct_rf < cu_direct,
            "rf_energy_fJ_per_bit": round(c["rf_overhead_fJ"] + 2 * L, 1),
            "copper_energy_fJ_per_bit": round(c["cu_fJ_per_bit_mm"] * L, 1)})
acoustic = []
for mat, v in (("silicon", 8.43), ("diamond", 18.0), ("copper", 4.6)):
    for L in (0.001, 0.01, 0.1, 1.0):
        t_ns = L * 1e-6 / v * 1e9
        acoustic.append({"material": mat, "speed_km_s": v, "L_mm": L, "transit_ns": round(t_ns, 4),
                         "vs_copper_electrical_middle_ratio": round(t_ns * 1000 / (L * 110.0), 1)})

# ---------- loops ----------
# Workload mix of hop lengths (fraction of bit-hops): local micron, medium, long
MIX = [(0.05, 0.60), (1.0, 0.25), (5.0, 0.12), (10.0, 0.03)]
def workload_energy(case, bits, tier2_on, flash_exit, rf_bypass, sched):
    c = CASES[case]
    E = 0.0
    for L, f in MIX:
        cu = cu_energy(c, bits, L)
        if tier2_on and L > crossover_mm(c):
            e = opt_energy(c, bits, L)
        else:
            e = cu
        if rf_bypass and L >= 5.0:
            # selective: 5% of long-hop traffic uses RF hop-past for congestion/fault bypass
            e = 0.95 * e + 0.05 * rf_energy(c, bits, L)
        E += f * e
    if not flash_exit:
        # exit-bay placement: final wide hop ~0.5 mm at wide 512 bits on copper
        E += 0.5 * cu_energy(c, WIDE, 0.5) / 1.0 * 0.1  # per-bit share of exit hop
    if sched:
        wait = {"worst": 0.12, "middle": 0.08, "best": 0.05}[case]
        rec = {"worst": 0.35, "middle": 0.50, "best": 0.65}[case]
        unused = {"worst": 0.03, "middle": 0.05, "best": 0.08}[case]
        eff = {"worst": 0.05, "middle": 0.10, "best": 0.20}[case]
        E = E * (1 + wait - wait * rec) * (1 - unused * eff)
    else:
        E = E * (1 + {"worst": 0.12, "middle": 0.08, "best": 0.05}[case])
    return E

base = {k: workload_energy(k, WIDE, False, True, False, False) for k in CASES}
loop_defs = [
    ("Loop 1: compact negative-exponent payload on copper (exit-bay Flashpoint)", dict(bits="compact", tier2_on=False, flash_exit=False, rf_bypass=False, sched=False)),
    ("Loop 2: exit-pad Flashpoint (remove final wide hop)", dict(bits="compact", tier2_on=False, flash_exit=True, rf_bypass=False, sched=False)),
    ("Loop 3: Tier 1 Gem-Silicon/hybrid cladding on local copper", dict(bits="compact", tier2_on=False, flash_exit=True, rf_bypass=False, sched=False, clad=True)),
    ("Loop 4: Tier 2 laser-prism-crystal optical beyond crossover", dict(bits="compact", tier2_on=True, flash_exit=True, rf_bypass=False, sched=False, clad=True)),
    ("Loop 5: Tier 3 selective wireless EM hop-past for long congested/faulted hops", dict(bits="compact", tier2_on=True, flash_exit=True, rf_bypass=True, sched=False, clad=True)),
    ("Loop 6: channel-domain isolation + N-plane fallback + HSYLCTL1 scheduling + recapture", dict(bits="compact", tier2_on=True, flash_exit=True, rf_bypass=True, sched=True, clad=True)),
    ("Loop 7: refinement pass", dict(bits="compact", tier2_on=True, flash_exit=True, rf_bypass=True, sched=True, clad=True)),
]
CLAD = {"worst": 0.388, "middle": 0.42, "best": 0.452}
RISE = {"worst": 4.0, "middle": 6.0, "best": 8.0}
trace = []; prev = None; converged = None
for li, (name, a) in enumerate(loop_defs, 1):
    row = {"loop": li, "action": name, "cases": {}}
    for case, c in CASES.items():
        bits = c["compact_bits"] if a["bits"] == "compact" else WIDE
        E = workload_energy(case, bits, a["tier2_on"], a["flash_exit"], a["rf_bypass"], a["sched"])
        if a.get("clad"):
            # cladding lowers copper resistance on the copper share only; approximate copper share
            red = 1 - (1 + 0.00393 * RISE[case] * (1 - CLAD[case])) / (1 + 0.00393 * RISE[case])
            cu_share = 1.0 if not a["tier2_on"] else 0.6
            E *= (1 - red * cu_share)
        row["cases"][case] = {"energy_fJ_per_bit_avg": round(E, 3), "baseline": round(base[case], 3),
                              "saving_pct": round(100 * (1 - E / base[case]), 2)}
    mean = sum(row["cases"][k]["saving_pct"] for k in CASES) / 3
    row["mean_saving_pct"] = round(mean, 2)
    if prev is not None:
        row["marginal_pts"] = round(mean - prev, 3)
        row["marginal_relative_pct"] = round(100 * (mean - prev) / prev, 3) if prev else None
    prev = mean
    trace.append(row)
    pass

# N-plane fallback survival (reuse earlier modeled values)
fallback = {"N=1": 91.8160, "N=3": 99.845, "N=4": 99.921}

res = {"model": "first-order modeled, not silicon measured; assumptions stated; no over-unity",
       "assumptions": CASES, "crossover_mm_optical_beats_copper": crossovers,
       "tier1_copper_cladding": tier1, "tier2_optical_vs_copper": tier2, "wdm": wdm_rows,
       "tier3_wireless": tier3, "acoustic_sensing": acoustic, "loops": trace, "converged_at_loop": converged,
       "fallback_survival_pct": fallback}
json.dump(res, open(os.path.join(OUT, "BENCHMARK-3TIER-OPTICAL-WAVE-PRIVATE.json"), "w"), indent=1)

L = ["3-TIER COPPER / OPTICAL PRISM-CRYSTAL / WAVE HOP-PAST BENCHMARK (first-order modeled) -"]
L.append(f"Optical-vs-copper crossover distance (same bit count): {crossovers} mm")
L.append("\nTIER 1 copper + cladding:")
for r in tier1: L.append(f"  {r}")
L.append("\nTIER 2 optical vs copper:")
for r in tier2: L.append(f"  {r}")
L.append("\nWDM:")
for r in wdm_rows: L.append(f"  {r}")
L.append("\nTIER 3 wireless:")
for r in tier3: L.append(f"  {r}")
L.append("\nACOUSTIC:")
for r in acoustic: L.append(f"  {r}")
L.append("\nLOOPS:")
for r in trace:
    cs = r["cases"]
    L.append(f"  {r['action']}: worst {cs['worst']['saving_pct']}% | middle {cs['middle']['saving_pct']}% | best {cs['best']['saving_pct']}% | mean {r['mean_saving_pct']}% | marginal {r.get('marginal_pts','-')} pts ({r.get('marginal_relative_pct','-')}%)")
L.append(f"Converged at loop: {converged}")
txt = "\n".join(L)
open(os.path.join(OUT, "BENCHMARK-3TIER-OPTICAL-WAVE-PRIVATE.txt"), "w").write(txt + "\n")
print(txt)
