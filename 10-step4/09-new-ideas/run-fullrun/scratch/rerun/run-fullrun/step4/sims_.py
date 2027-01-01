#!/usr/bin/env python3
"""First-order sims/tests for  new rows. Honest worst/mid/best. No over-unity. Model-only / assumed inputs flagged. needs_bench never blocks."""
import json, math
from pathlib import Path
OUT = Path("/workspace/legal/09-new-ideas/run-fullrun-/scratch/rerun/run-fullrun-/step4")
results = []

def rec(name, serves, inputs, worst, mid, best, unit, notes, needs_bench=True, model_only=True):
    results.append({
        "sim": name, "serves": serves, "inputs": inputs,
        "worst": worst, "mid": mid, "best": best, "unit": unit,
        "notes": notes, "needs_bench": needs_bench, "model_only": model_only,
        "over_unity": False,
    })

# 1. Stack / natural convection loop (#371, #276, , )
# Driving pressure ΔP ≈ ρ g h ΔT / T   (same form as filed PPA-17 §10.20)
# Mass-flow scale ṁ ≈ Cd A sqrt(2 ρ ΔP). Heat Q ≈ ṁ cp ΔT.
# ASSUMED: air, T=293 K, Cd=0.6, A=0.05 m² (a small wall-channel set). Heights and ΔT swept.
rho, g, T0, Cd, A, cp = 1.2, 9.81, 293.0, 0.6, 0.05, 1005.0
def conv_Q(h, dT):
    dP = rho * g * h * (dT / T0)
    mdot = Cd * A * math.sqrt(max(2 * rho * dP, 0.0))
    return dP, mdot, mdot * cp * dT  # watts
w = conv_Q(1.0, 2.0)   # short channel, small ΔT
m = conv_Q(3.0, 8.0)
b = conv_Q(8.0, 20.0)
rec("sim_convection_loop_", ["INV-371","INV-351","INV-276","#276","#151","#356"],
    {"fluid":"air ASSUMED", "Cd":0.6, "A_m2":0.05, "T_K":293,
     "worst":"h=1 m, dT=2 K", "mid":"h=3 m, dT=8 K", "best":"h=8 m, dT=20 K"},
    round(w[2],1), round(m[2],1), round(b[2],1), "W heat carried (model)",
    "Pointer only, not proof. Same ΔP form as filed PPA-17 §10.20 (optional-spec wording, not the). Water/gel loops would differ (higher rho, different cp) and are a kept mode, not scored here. Gravity/aqueduct #151 and pump-free multi-loop #356 stay as modes. No energy is created; fan/pump backup remains. needs bench in a wall-channel mockup.")

# 2. Ice store above vs below (#351 vs PN-7 draft 1668)
# Latent heat of ice 334 kJ/kg is a public number. Store masses ASSUMED at PN-7 tier examples (0.5, 1, 2.5 m³) * 917 kg/m3 * usable fraction 0.7 ASSUMED.
Lh = 334e3
def ice_kwh(vol, frac=0.7, dens=917):
    return vol * dens * frac * Lh / 3.6e6
rec("sim_ice_store_capacity_", ["INV-351","INV-371","INV-332","#2"],
    {"L_kJ_kg":334, "density_kg_m3":917, "usable_frac_ASSUMED":0.7,
     "vols_m3_from_PN7_examples_ASSUMED":{"C":0.5,"M":1.0,"P":2.5}},
    round(ice_kwh(0.5),2), round(ice_kwh(1.0),2), round(ice_kwh(2.5),2), "kWh latent (model, usable frac ASSUMED)",
    "Capacity only. Placement (always above, warming the floor above) is  rule and is NOT in the PN-7 draft (draft puts the store below). This sim does not decide placement; it only sizes latent capacity. Heat-path and floor-warming are needs bench. No invented COP.")

# 3. Placement qualitative score: above vs below (model flag, not a measured winner)
# A simple resistance argument: store above lets buoyant warm fluid rise into the store (same physics as #371). Below fights buoyancy unless pumped.
rec("sim_ice_placement_buoyancy_", ["INV-351","INV-371"],
    {"model":"sign of buoyancy assist: +1 if store above heat source, -1 if below, 0 if side-only",
     "not_a_measured_deltaT": True},
    -1, 0, 1, "buoyancy-assist sign (model: below / side / above)",
    "This is a sign check, not a performance number. The words prefer , tests for optimal placement. needs bench. Do not treat +1 as a proven efficiency gain.")

# 4. Steam-riser leftover power (#343)
# ASSUMED low-pressure leftover steam 1 atm gauge to 2 bar abs, h_fg ~ 2200 kJ/kg public; mass flow ASSUMED 0.01 / 0.05 / 0.2 kg/s (unknown without the building). Elec conversion ASSUMED 0.05 / 0.10 / 0.15 (small turbine or similar; not measured).
def steam_kw(mdot, eta, h=2.2e6):
    return mdot * h * eta / 1000.0
rec("sim_steam_riser_power_", ["INV-343"],
    {"h_fg_J_kg_public":2.2e6, "mdot_kg_s_ASSUMED":[0.01,0.05,0.2], "eta_ASSUMED":[0.05,0.10,0.15],
     "building_steam_unknown": True},
    round(steam_kw(0.01,0.05),2), round(steam_kw(0.05,0.10),2), round(steam_kw(0.2,0.15),2), "kW electric (model, ASSUMED mdot and eta)",
    "Highly assumed. Real leftover steam is building-specific. Keep credit / owner / tools-hydraulics / worker-warmth as modes (, ). Conversion losses count. needs bench / a measured steam leftover. Do not use these kW in a claim.")

# 5. Lock doors + master flush (#367 #368)
# Time to close N sections in order, and drain/pump time. ASSUMED close 10/5/2 s per door, N=8 sections ASSUMED, drain via surface points 60/30/10 s per section (unknown).
def flush_s(t_door, t_drain, N=8, overlap=0.0):
    # sequential in proper order (the words); overlap 0 unless tests allow
    return N * (t_door + t_drain) * (1-overlap)
rec("sim_master_flush_sequence_", ["INV-367","INV-368","#167","#321"],
    {"N_sections_ASSUMED":8, "order":"sequential (the: proper order)",
     "t_door_s_ASSUMED":[10,5,2], "t_drain_s_ASSUMED":[60,30,10],
     "modes_kept":["auto","manual","pumps","gravity","plumbing","surface points"]},
    flush_s(10,60), flush_s(5,30), flush_s(2,10), "s to seal+drain 8 sections sequential (model, ASSUMED)",
    "Sequence only, not a watertightness proof. Pressure handling by per-section surface drains is needs bench. Auto and manual both kept. Pump vs gravity vs plumbing vs surface points all kept as modes until tests pick per case. Public tunnel flood doors standing alone are PUBLIC.")

# 6. Pump-free multi-loop + compression (#356)
# Compression work to restore head: W = m g h / eta_pump. Gravity loop still needs lift somewhere (the #151 honesty).
rec("sim_pumpfree_head_cost_", ["INV-356","#151"],
    {"m_kg_s_ASSUMED":0.2, "h_m":[1,3,8], "eta_ASSUMED":0.5, "rule":"no over-unity; lift costs energy"},
    round(0.2*9.81*8/0.5,1), round(0.2*9.81*3/0.5,1), round(0.2*9.81*1/0.5,1), "W continuous lift cost at 0.2 kg/s (model; worst=tallest head)",
    "Shows the energy cost of restoring head, not a gain. A 'pump-free' loop is not free energy. Compression chambers are a mode; their work also counts. needs bench.")

# 7. Vibration recapture after dampeners (#345)
# Recapture <= unused leftover * eta < 100%. ASSUMED leftover vibration 1 / 10 / 50 W, eta 0.05 / 0.15 / 0.30.
rec("sim_vibration_recapture_", ["INV-345","#171"],
    {"leftover_W_ASSUMED":[1,10,50], "eta_ASSUMED":[0.05,0.15,0.30], "cap":"cannot exceed unused leftover"},
    round(1*0.05,2), round(10*0.15,2), round(50*0.30,2), "W recovered (model, ASSUMED leftover and eta)",
    "Standing recapture rule : never drop a small return; recovered power cannot exceed the unused leftover, then reduced by converter efficiency. needs bench. If leftover is none, recovered is none.")

# 8. Latch outage battery box (#361)
# ASSUMED 2 J per latch actuation, 8 / 24 / 80 latches, 5 actuations reserve, converter eta 0.8, 3x margin.
def batt_wh(n, j=2.0, acts=5, eta=0.8, margin=3):
    return n * j * acts * margin / eta / 3600.0
rec("sim_latch_outage_battery_", ["INV-361","INV-360"],
    {"J_per_actuation_ASSUMED":2.0, "actuations_reserve":5, "eta":0.8, "margin":3,
     "N_ASSUMED":[8,24,80], "modes":["closed","open","mixed","hand"]},
    round(batt_wh(8),4), round(batt_wh(24),4), round(batt_wh(80),4), "Wh stored (model, ASSUMED)",
    "Sizing pointer for the small battery box. Syldrun control when present is a mode; standard power-off stays. needs bench. 'Best amount' left to tests.")

# 9. Ground hub receive (#369) — PUBLIC SBSP efficiency bands only, not the measured performance
# ASSUMED received RF/optical 1 / 10 / 100 MW at the aperture; end-to-end rectenna/PV eta ASSUMED 0.15 / 0.40 / 0.60 (public literature bands, not the).
rec("sim_ground_hub_receive_", ["INV-369","INV-370","INV-372","#322"],
    {"P_in_MW_ASSUMED_scale":[1,10,100], "eta_ASSUMED_public_bands":[0.15,0.40,0.60],
     "flag":"PUBLIC efficiency bands, not the measured hub"},
    1*0.15, 10*0.40, 100*0.60, "MW delivered at ASSUMED input and PUBLIC eta (model only)",
    "Not a claim that the hub delivers these MW. Input scale is assumed. Efficiency bands are public SBSP/rectenna/PV figures, not the tests. 'Unlimited, limited only by capacity' () is a goal, not a measured number. Safety if something crosses the beam, and nose/eye sensing (#277/#285) as options, are needs bench. PN-5B TW-21 draft does not yet describe this hub.")

# 10. Nose/eye beam-path safety — logical coverage only
rec("sim_nose_eye_beam_safety_", ["STAND-NOSE-EYE","#277","#285","INV-369"],
    {"model":"logical: presence of a sensing option on beam and site", "no_detection_rate_invented": True},
    0, 1, 1, "option present (0 no / 1 yes); mid=on-site only, best=path+site",
    "No invented detection or false-alarm rates. The nose (#277, filed PPA-17 claims 139-144) and eye-like (#285, filed claims 171-175) stay options wherever sensing fits (). How they fit the beam is needs bench.")

# 11. Build-in-space eligibility screen (logical, supported items only)
# This run lists categories, not a secret/military inventory in the open file.
rec("sim_build_in_space_screen_", ["STAND-SPACE-BUILD","INV-370","INV-365","INV-354"],
    {"rule":"include if possible and supported; sealed/military named-only; space rescue civil only"},
    None, None, None, "see SPACE-BUILD-LIST-.md (open categories only)",
    "Not a physics score. Open list is qualitative. Sealed items stay named-only and are not expanded here.")

# 12. Two-way cable (#358) — direction utilization, not a new SI unit
rec("sim_twoway_cable_monitor_", ["INV-358"],
    {"model":"when energy is not flowing back, that path is free for monitoring (logical)"},
    0, 1, 1, "monitor-path available when return energy is unused (0/1)",
    "Logical mode check only. Needs bench on the best cable for the use. No invented TB/s or loss numbers.")

outp = OUT/"SIM-RESULTS-.json"
outp.write_text(json.dumps(results, indent=2))
outp.chmod(0o600)
print("sims", len(results))
for r in results:
    print(r["sim"], r["worst"], r["mid"], r["best"], r["unit"][:40])
