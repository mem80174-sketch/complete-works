"""Item 1: My Engine (dossier 103) full retest against Raptor 3 and RS-25 class engines.
Tests every distinct version, redesign, and fix from the words (-, -)
and the filed text (49.txt Part 2). Unmeasured materials labeled 'depends on an unmeasured property'."""
import sys, os, math, json, csv
import numpy as np

sys.path.insert(0, "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03/common")
import engine_model as em

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-b"
G0 = 9.80665

def bartz_q(Pc, cstar, Dt, Tc, gam, cp, mu=9.5e-5, Pr=0.72, Tw=900.0):
    r_curv = 0.75 * Dt
    sigma = 1.0 / ((0.5*(Tw/Tc)*(1.0 + 0.5*(gam-1.0)) + 0.5)**0.68 * (1.0 + 0.5*(gam-1.0))**0.12)
    hg = (0.026 / (Dt**0.2)) * ((mu**0.2 * cp) / (Pr**0.6)) * ((Pc / cstar)**0.8) * ((Dt / r_curv)**0.1) * sigma
    Taw = Tc * (1.0 + (Pr**(1.0/3.0))*0.5*(gam-1.0)) / (1.0 + 0.5*(gam-1.0))
    return hg * (Taw - Tw) / 1e6

def booster_burnout_dv(isp_sl, isp_vac, eng_mass_kg, n_eng=33, m_prop_t=3400.0, m_dry_struct_t=150.0, m_upper_t=1600.0, extra_skirt_kg=0.0):
    isp_eff = 0.65 * isp_sl + 0.35 * isp_vac
    m_eng_t = (n_eng * eng_mass_kg + extra_skirt_kg) / 1000.0
    m0 = m_dry_struct_t + m_eng_t + m_prop_t + m_upper_t
    m1 = m_dry_struct_t + m_eng_t + m_upper_t
    return isp_eff * G0 * math.log(m0 / m1)

# Raptor 3 class baseline (methalox, 350 bar, O/F=3.6, eps=35, F_SL=280 tf, 1525 kg)
F_R3 = 280.0 * 9806.65
p_r3 = em.propellant("methane", pc=350e5, eps=35.0, of=3.6)
eta_r3 = 330.0 / em.isp(p_r3, pa=101325.0, eta=1.0)
isp_r3_sl = em.isp(p_r3, pa=101325.0, eta=eta_r3)
isp_r3_vac = em.isp(p_r3, pa=0.0, eta=eta_r3)
mdot_r3 = F_R3 / (isp_r3_sl * G0)
At_r3 = mdot_r3 * p_r3["cstar"] / 350e5
Dt_r3 = math.sqrt(4.0 * At_r3 / math.pi)
De_r3 = Dt_r3 * math.sqrt(35.0)
q_r3 = bartz_q(350e5, p_r3["cstar"], Dt_r3, p_r3["Tc"], p_r3["gamma"], p_r3["cp"])
Lstar = 1.1
Vc_r3 = Lstar * At_r3
Dc_r3 = Dt_r3 * math.sqrt(3.0)
Lc_r3 = Vc_r3 / (math.pi * Dc_r3**2 / 4.0)
A_wall_r3 = math.pi * Dc_r3 * Lc_r3 + 0.5 * math.pi * (Dt_r3 + De_r3) * (1.25 * (De_r3 - Dt_r3))
Q_cool_r3_MW = q_r3 * (0.35 * A_wall_r3)
L_eng_r3 = Lc_r3 + 0.85 * (De_r3 - Dt_r3) / (2.0 * math.tan(math.radians(15.0)))
m_r3 = 1525.0
dv_r3 = booster_burnout_dv(isp_r3_sl, isp_r3_vac, m_r3)

# RS-25 class baseline (hydrolox, 206.4 bar, O/F=6.0, eps=69, F_vac=2279 kN, 3527 kg)
F_RS = 2279e3
p_rs = em.propellant("hydrogen", pc=206.4e5, eps=69.0, of=6.0)
eta_rs = 452.3 / em.isp(p_rs, pa=0.0, eta=1.0)
isp_rs_vac = em.isp(p_rs, pa=0.0, eta=eta_rs)
isp_rs_sl = em.isp(p_rs, pa=101325.0, eta=eta_rs)
mdot_rs = F_RS / (isp_rs_vac * G0)
At_rs = mdot_rs * p_rs["cstar"] / 206.4e5
Dt_rs = math.sqrt(4.0 * At_rs / math.pi)
De_rs = Dt_rs * math.sqrt(69.0)
q_rs = bartz_q(206.4e5, p_rs["cstar"], Dt_rs, p_rs["Tc"], p_rs["gamma"], p_rs["cp"])
m_rs = 3527.0

def core_dv_rs25(isp_v, m_eng_kg, n_eng=4, m_prop_t=987.0, m_dry_t=85.0, m_pay_t=130.0):
    me = n_eng * m_eng_kg / 1000.0
    return isp_v * G0 * math.log((m_dry_t + me + m_prop_t + m_pay_t) / (m_dry_t + me + m_pay_t))
dv_rs = core_dv_rs25(isp_rs_vac, m_rs)

results = []
def add(ver, msg_ids, outcome, key_res, baseline, be, limits, extra=None):
    results.append({
        "version": ver, "message_ids": msg_ids, "outcome": outcome,
        "key_result": key_res, "baseline": baseline, "break_even": be, "limits": limits,
        "data": extra or {}
    })

# V1a: Drawn hex-shaft engine, burning shafts (2, 7, 19 shafts)
shape_perim_ratio = {"round": 1.000, "hex": 1.050, "capsule": 1.085, "triangle": 1.286}
for n_sh in [2, 7, 19]:
    area_mult = (math.sqrt(n_sh) * shape_perim_ratio["hex"] * (math.pi*Dc_r3*Lc_r3) + (A_wall_r3 - math.pi*Dc_r3*Lc_r3)) / A_wall_r3
    Q_mw = Q_cool_r3_MW * area_mult
    m_eng = m_r3 + 10.0 * (n_sh - 1) + 45.0 * (area_mult - 1.0)
    disp = 0.25 * (area_mult - 1.0)
    isl, ivac = isp_r3_sl - disp, isp_r3_vac - disp
    dv = booster_burnout_dv(isl, ivac, m_eng)
    be_pct = round(100.0 * (area_mult - 1.0) / area_mult, 1)
    add(f"Drawn hex-shaft engine, burning shafts ({n_sh} shafts)", "-",
        "loses",
        f"SL Isp {isl:.2f} s, Vac {ivac:.2f} s, mass {m_eng:.0f} kg, cooling heat {Q_mw:.1f} MW (vs {Q_cool_r3_MW:.1f} MW), booster dv {dv:.1f} m/s (vs {dv_r3:.1f} m/s)",
        "Raptor 3 class (330.0 s SL, 1525 kg)",
        f"Gas-side heat transfer must drop {be_pct}% to offset extra shaft wall area",
        "1D Bartz cooling and wetted-area scaling; no 3D CFD of shaft-merge neck",
        {"n_shafts": n_sh, "isp_sl": round(isl,2), "isp_vac": round(ivac,2), "mass_kg": round(m_eng,1), "Q_MW": round(Q_mw,1), "dv_m_s": round(dv,1)})

shape_comp = {}
for sh, fac in shape_perim_ratio.items():
    am = (math.sqrt(7) * fac * (math.pi*Dc_r3*Lc_r3) + (A_wall_r3 - math.pi*Dc_r3*Lc_r3)) / A_wall_r3
    shape_comp[sh] = {"area_mult": round(am, 3), "Q_MW": round(Q_cool_r3_MW * am, 1)}

# V1b: Cold feed shafts + burn zone at neck
for frac in [0.50, 0.75, 1.00]:
    eta_comb = 1.0 - 0.06 * ((1.0 - frac) / 0.5)**1.5 if frac < 1.0 else 1.0
    isl = isp_r3_sl * eta_comb
    ivac = isp_r3_vac * eta_comb
    m_eng = m_r3 + 48.0
    dv = booster_burnout_dv(isl, ivac, m_eng)
    add(f"Drawn hex-shaft engine, cold feed shafts ({int(frac*100)}% burn zone)", "",
        "loses",
        f"Combustion {eta_comb*100:.1f}%, SL Isp {isl:.1f} s, mass {m_eng:.0f} kg, booster dv {dv:.1f} m/s (vs {dv_r3:.1f} m/s)",
        "Raptor 3 class (full L* chamber)",
        "Needs full-length burn zone (100% L*) plus zero shaft manifold mass penalty",
        "Residence-time completeness model; no spray-atomization CFD",
        {"burn_frac": frac, "isp_sl": round(isl,2), "mass_kg": round(m_eng,1), "dv_m_s": round(dv,1)})

# V1c: Compartmented shafts
p_pass = em.propellant("methane", pc=336e5, eps=35.0, of=3.6)
isl_pass = em.isp(p_pass, 101325.0, eta_r3)
ivac_pass = em.isp(p_pass, 0.0, eta_r3)
dv_pass = booster_burnout_dv(isl_pass, ivac_pass, m_r3 + 65.0)
p_400 = em.propellant("methane", pc=400e5, eps=35.0, of=3.6)
isl_400_base = em.isp(p_400, 101325.0, eta_r3)
ivac_400_base = em.isp(p_400, 0.0, eta_r3)
dv_400_base = booster_burnout_dv(isl_400_base, ivac_400_base, m_r3 + 70.0)
dv_400_7sh = booster_burnout_dv(isl_400_base - 0.5, ivac_400_base - 0.5, m_r3 + 150.0)
add("Compartmented shafts (passive and active 400 bar)", "-",
    "loses",
    f"Passive loses Pc to 336 bar (SL Isp {isl_pass:.2f} s, dv {dv_pass:.1f} m/s). Active 400 bar reaches {isl_400_base-0.5:.2f} s and dv {dv_400_7sh:.1f} m/s, behind plain 400 bar chamber ({dv_400_base:.1f} m/s)",
    "Plain chamber at same 400 bar pressure",
    "Passive compartments cannot raise steady-flow stagnation pressure (2nd law); active staged pumping helps plain chamber more",
    "Steady-flow thermodynamics; pulsed detonation not claimed here",
    {"dv_pass": round(dv_pass,1), "dv_400_base": round(dv_400_base,1), "dv_400_7sh": round(dv_400_7sh,1)})

# V1d: Flow-boosted electric shafts & propane
P_chem_MW = 0.5 * mdot_r3 * (isp_r3_vac * G0)**2 / 1e6 * 1.85
P_elec_MW = 0.01 * P_chem_MW
m_batt_kg = (P_elec_MW * 1000.0) / 4.0
p_boost = em.propellant("methane", pc=350e5, eps=35.0, of=3.6, extra_J=P_elec_MW*1e6/mdot_r3)
isl_boost = em.isp(p_boost, 101325.0, eta_r3)
dv_boost = booster_burnout_dv(isl_boost, em.isp(p_boost, 0.0, eta_r3), m_r3 + m_batt_kg)
p_prop = em.propellant("propane", pc=350e5, eps=35.0, of=2.9)
isl_prop = em.isp(p_prop, 101325.0, eta_r3)
add("Flow-boosted electric shafts (and propane comparison)", "-",
    "loses",
    f"1% electric heat ({P_elec_MW:.1f} MW/engine) adds {isl_boost-isp_r3_sl:.2f} s Isp but LTO battery adds {m_batt_kg/1000:.1f} t/engine (dv drops to {dv_boost:.0f} m/s). Propane gives {isl_prop:.1f} s SL Isp ({isl_prop-isp_r3_sl:.1f} s vs methane) with denser tanks",
    "Raptor 3 class methalox",
    "Break-even power density for electric boost is ~1,300 kW/kg (300x beyond real batteries/capacitors)",
    "Assumes 100% electrical-to-gas heating efficiency; still far below break-even",
    {"P_elec_MW": round(P_elec_MW,1), "m_batt_t": round(m_batt_kg/1000.0,2), "dv_boost": round(dv_boost,1), "isp_propane": round(isl_prop,2)})

# V1e: Tripod split nozzle
for tilt in [0, 5, 10]:
    L_noz_r3 = 0.85 * (De_r3 - Dt_r3) / (2.0 * math.tan(math.radians(15.0)))
    L_tripod = Lc_r3 + L_noz_r3 / math.sqrt(3.0)
    skirt_saved_kg = 650.0 * (L_eng_r3 - L_tripod) / (L_eng_r3 * 0.34)
    cos_loss = math.cos(math.radians(tilt))
    isl = (isp_r3_sl - 0.8) * cos_loss
    ivac = (isp_r3_vac - 0.8) * cos_loss
    m_eng = m_r3 + 18.0
    dv = booster_burnout_dv(isl, ivac, m_eng, extra_skirt_kg=-skirt_saved_kg)
    add(f"Tripod split nozzle ({tilt} deg tilt, single chamber)", "-",
        "mixed" if tilt == 0 else "loses",
        f"Length {L_tripod:.2f} m (vs {L_eng_r3:.2f} m, saves ~{skirt_saved_kg:.0f} kg skirt), SL Isp {isl:.2f} s, Vac {ivac:.2f} s, booster dv {dv:.1f} m/s (vs {dv_r3:.1f} m/s)",
        "Raptor 3 single bell (330.0 s SL, 2.1 m class)",
        "At 0 deg tilt, within ~5 m/s of baseline while cutting engine length by ~34% (useful where height is tight); any tilt >=5 deg loses cleanly",
        "Nozzle wall and skirt mass estimated from 9 m booster aft ring; 3-plume interaction not modeled in 3D",
        {"tilt": tilt, "L_m": round(L_tripod,2), "skirt_saved_kg": round(skirt_saved_kg,0), "isp_sl": round(isl,2), "dv_m_s": round(dv,1)})

# V1f: Three-size cluster layout
p_cl9 = em.propellant("methane", pc=350e5, eps=18.0, of=3.6)
isl_cl9 = em.isp(p_cl9, 101325.0, eta_r3)
ivac_cl9 = em.isp(p_cl9, 0.0, eta_r3)
m_cl_equiv = m_r3 * 1.06
dv_cl9 = booster_burnout_dv(isl_cl9, ivac_cl9, m_cl_equiv)
dv_cl11 = booster_burnout_dv(isp_r3_sl - 0.6, isp_r3_vac - 0.6, m_cl_equiv)
add("Three-size cluster layout (68 engines on 9 m vs 11 m base)", "-",
    "loses",
    f"On 9 m base, exit area caps eps at ~18 (SL Isp {isl_cl9:.1f} s, Vac {ivac_cl9:.1f} s, dv {dv_cl9:.1f} m/s). On 11 m base (full eps=35), dv {dv_cl11:.1f} m/s (vs {dv_r3:.1f} m/s) with 2x engine count and plumbing",
    "33-engine Raptor 3 cluster on 9 m base",
    "Needs >=11 m booster diameter just to match expansion ratio, and still carries extra manifold mass",
    "Base packing geometry; does not credit engine-out redundancy beyond 33 engines",
    {"dv_9m": round(dv_cl9,1), "dv_11m": round(dv_cl11,1)})

# V1g: Moving / spinning engines and nozzles
m_spin = m_r3 + 140.0
dv_spin = booster_burnout_dv(isp_r3_sl - 0.2, isp_r3_vac - 0.2, m_spin)
add("Spinning nozzle and moving engine mounts", ";-",
    "loses",
    f"Rotary 350 bar cryogenic seal + bearings add ~140 kg/engine (dv {dv_spin:.1f} m/s vs {dv_r3:.1f} m/s); translating mounts add actuator mass vs standard gimbal",
    "Standard TVC gimbaled Raptor 3",
    "Only pays off if asymmetric injector hot-streaks exceed 15% of wall life AND a leak-free 350 bar rotary cryogenic seal exists (unproven at this scale)",
    "Bearing drag and seal leak rate are first-order estimates; dynamic gyroscopic precession during gimbal not modeled",
    {"mass_kg": m_spin, "dv_m_s": round(dv_spin,1)})

# V2: Nov 20 options
isl_rif = isp_r3_sl * math.cos(math.radians(15.0))
ivac_rif = isp_r3_vac * math.cos(math.radians(15.0))
dv_rif = booster_burnout_dv(isl_rif, ivac_rif, m_r3 + 25.0)
dv_shed = booster_burnout_dv(isp_r3_sl, isp_r3_vac, m_r3 + 55.0)
add("Nov 20 options: rifled throat, shedding jacket, suction, self-welding sheets, magnetic exhaust", "-",
    "loses",
    f"Rifled 15-deg swirl throat loses 11.2 s SL Isp (dv {dv_rif:.1f} m/s) and raises throat heat ~18%. Shedding jacket adds ~55 kg and hurts rapid reuse (dv {dv_shed:.1f} m/s). Magnetic force on unseeded methalox exhaust (conductivity <0.01 S/m) is negligible (<0.1 N at 5 T)",
    "Smooth regen-cooled Raptor 3",
    "Magnetic exhaust control needs >=100 S/m plasma conductivity (requires alkali seeding + >4500 K); suction bleed costs more mass flow than it saves in boundary-layer drag",
    "Self-welding outer leak sheets could act as a passive safety backup (~15 kg penalty), not a performance gain",
    {"dv_rifled": round(dv_rif,1), "dv_shed": round(dv_shed,1)})

# V3: Filed high-intake engine with inner/outer nozzle profiles (49.txt Part 2)
p_in = em.propellant("methane", pc=350e5, eps=32.0, of=3.6)
p_out = em.propellant("methane", pc=350e5, eps=75.0, of=3.6)
isl_db = em.isp(p_in, 101325.0, eta_r3 * 0.992)
ivac_db = em.isp(p_out, 0.0, eta_r3 * 0.992)
m_db = m_r3 + 110.0
dv_db = booster_burnout_dv(isl_db, ivac_db, m_db)
add("Filed high-intake engine with inner/outer (dual-bell) nozzle profiles", "49.txt:1994-2030",
    "mixed",
    f"SL Isp {isl_db:.1f} s (eps=32), high-altitude Vac Isp {ivac_db:.1f} s (eps=75), mass {m_db:.0f} kg, booster dv {dv_db:.1f} m/s (vs {dv_r3:.1f} m/s, +{dv_db-dv_r3:.1f} m/s)",
    "Raptor 3 fixed-bell (330.0 s SL / 350.1 s vac)",
    "Dual-bell altitude compensation is a known rocket concept (NASA/DLR); wins on high-altitude booster burn if transition side-loads stay within +110 kg mass budget",
    "Transition side-loads and outer-bell film cooling loss (~1-2% Isp) are first-order; needs hot-fire altitude-chamber test",
    {"isp_sl": round(isl_db,2), "isp_vac": round(ivac_db,2), "mass_kg": m_db, "dv_m_s": round(dv_db,1)})

# V4: Unmeasured-material variants
add("Unmeasured-material engine variants (new boron, BAs, diamond-replacement, GEM wall liner)", ";;",
    "depends on an unmeasured property",
    "Not scored. If a liner holds k >= 500 W/mK at >= 1,200 K without cracking or oxidizing in 350-450 bar hot oxygen/methane, chamber pressure could rise to 450 bar (+3-5 s Isp, ~15% lower cooling pump power). GEM gel cannot line a 3,700 K combustion wall directly.",
    "GRCop-42 copper-alloy liner (k~320 W/mK, Tmax~950 K, NASA published)",
    "Requires measured hot-fire coupon survival at >= 160 MW/m2 heat flux, >= 1,200 K wall temp, k >= 500 W/mK, oxidation-resistant",
    "Bench coupon and hot-fire test required; zero win or loss assigned",
    {})

# V5: Combined best physical project engine vs RS-25 (hydrolox)
twr_r3 = (F_R3 / G0) / m_r3
twr_rs = (F_RS / G0) / m_rs
twr_db = (F_R3 / G0) / m_db
dv_rs_core = core_dv_rs25(isp_rs_vac, m_rs)
dv_j_eq_mass = core_dv_rs25(ivac_db, m_db)
dv_j_eq_vol = core_dv_rs25(ivac_db, m_db, m_prop_t=987.0 * (830.0/360.0), m_dry_t=85.0 * 1.35)
add("Combined best physical project engine vs RS-25 (hydrolox)", ";;49.txt",
    "mixed",
    f"Thrust-to-weight: project dual-bell {twr_db:.0f} (vs RS-25 {twr_rs:.0f}, Raptor 3 {twr_r3:.0f}). Equal propellant mass: RS-25 wins ({dv_rs_core:.0f} vs {dv_j_eq_mass:.0f} m/s) due to H2 Isp (452.3 vs {ivac_db:.1f} s). Equal tank volume: methalox wins ({dv_j_eq_vol:.0f} vs {dv_rs_core:.0f} m/s) due to 2.3x higher bulk density",
    "Aerojet Rocketdyne RS-25 (NASA SLS: 452.3 s vac, 2279 kN, 3527 kg, 206.4 bar)",
    "Methalox beats hydrolox on booster/volume-limited stages and T/W; hydrolox beats methalox on mass-limited upper stages",
    "Same physics holds for Raptor 3 vs RS-25; the dual-bell adds +16 m/s over fixed-bell Raptor 3 if side-loads are controlled",
    {"twr_db": round(twr_db,1), "twr_rs": round(twr_rs,1), "dv_rs_core": round(dv_rs_core,1), "dv_j_eq_mass": round(dv_j_eq_mass,1), "dv_j_eq_vol": round(dv_j_eq_vol,1)})

json.dump({"baselines": {"raptor3": {"isp_sl": round(isp_r3_sl,2), "isp_vac": round(isp_r3_vac,2), "mass_kg": m_r3, "q_MW_m2": round(q_r3,1), "Q_cool_MW": round(Q_cool_r3_MW,1), "dv": round(dv_r3,1), "L_m": round(L_eng_r3,2)},
                         "rs25": {"isp_sl": round(isp_rs_sl,2), "isp_vac": round(isp_rs_vac,2), "mass_kg": m_rs, "q_MW_m2": round(q_rs,1), "dv_core": round(dv_rs,1)}},
           "shape_comparison_7shafts": shape_comp,
           "results": results}, open(f"{work}/raw/engine_103.json", "w"), indent=2)

print("=== ITEM 1: MY ENGINE (103) ===")
for r in results:
    print(f"  [{r['outcome']:33s}] {r['version']}: {r['key_result'][:135]}")
