"""Test ALL pod jobs together AND the whole ship built to maximize payload vs Starship Block 3 and real job-specific alternatives."""
import json, math

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-c-pods"
G0 = 9.80665

# Load calibrated Starship Block 3 LEO effective delta-v from t03-review-b (100.0 t LEO, 154.5 t Mars, 100.4 t Moon)
rb = json.load(open("/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-b/raw/rocket_missions.json"))
DV_LEO_CAL = rb["dv_leo_calibrated"]

def leo_payload(m_b_prop, m_b_dry, m_b_res, isp_b, m_s_prop, m_s_dry, m_s_res, isp_s, dv_tot):
    def res(mp):
        ms0 = m_s_dry + m_s_prop + mp
        ms1 = m_s_dry + m_s_res + mp
        dv_s = isp_s * G0 * math.log(ms0 / ms1)
        mb0 = m_b_dry + m_b_prop + ms0
        mb1 = m_b_dry + m_b_res + ms0
        dv_b = isp_b * G0 * math.log(mb0 / mb1)
        return (dv_b + dv_s) - dv_tot
    lo, hi = -50.0, 350.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if res(mid) > 0: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)

def deep_space_cargo(m_prop_usable, m_dry, isp_s, dv_tot):
    mr = math.exp(dv_tot / (isp_s * G0))
    return m_prop_usable / (mr - 1.0) - m_dry

def staged_deep_space_cargo(m_prop1, m_prop2, m_drop_dry, m_dry_final, isp_s, dv_tot):
    # Burn m_prop1 (top fuel-hold pod), jettison empty pod (m_drop_dry) mid-mission, burn m_prop2 with m_dry_final!
    def res(mc):
        m2_1 = m_dry_final + mc
        m2_0 = m2_1 + m_prop2
        dv2 = isp_s * G0 * math.log(m2_0 / m2_1)
        m1_1 = m2_0 + m_drop_dry
        m1_0 = m1_1 + m_prop1
        dv1 = isp_s * G0 * math.log(m1_0 / m1_1)
        return (dv1 + dv2) - dv_tot
    lo, hi = -50.0, 400.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if res(mid) > 0: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)

results = []
def add(section, ver, msg_ids, outcome, key_res, baseline, be, limits, data=None):
    results.append({"section": section, "version": ver, "message_ids": msg_ids, "outcome": outcome,
                    "key_result": key_res, "baseline": baseline, "break_even": be, "limits": limits, "data": data or {}})

# ==============================================================================
# PART 1: EVERY POD JOB TESTED AGAINST ITS REAL ALTERNATIVE
# ==============================================================================

# Job 1: Sealed multi-room mission load-out sections (kitchen, living, play, robots, medical; -)
vol_pod = math.pi * (4.5**2) * 6.0  # 381.7 m3 (9 m dia x 6 m tall cylinder pod)
m_pod_shell = 14.5  # t (304L shell + 2 bulkheads + interlock ring + ECLSS)
m_pod_outfitted = 27.0  # t (with kitchen, living, play, medical, robots)
vpt_outfitted = vol_pod / m_pod_outfitted  # 14.14 m3/t
vpt_iss_destiny = 106.0 / 14.5             # 7.31 m3/t
vpt_iss_whole = 916.0 / 420.0              # 2.18 m3/t
add("Pod Job 1: Habitat & Load-Out", "Sealed 9 m multi-room mission load-out sections (kitchen, living, play, robots, medical)",
    ";;;;61.txt", "wins",
    f"9 m x 6 m sealed pod gives {vol_pod:.0f} m3 pressurized volume at {m_pod_outfitted:.1f} t outfitted ({vpt_outfitted:.1f} m3/t), nearly 2x ISS Destiny/Axiom 4.4 m modules ({vpt_iss_destiny:.1f} m3/t) and 6.5x whole-ISS ({vpt_iss_whole:.2f} m3/t), with swappable ground-loaded interiors. Trade-off vs welded Starship bay is +1.81 t for two push-and-twist rings + reentry seam purge.",
    "NASA ISS Destiny/Harmony & Axiom 4.4 m modules (7.3 m3/t module-only, 2.18 m3/t whole ISS; NASA ISS Fact Sheet) and welded Starship 1,000 m3 bay",
    "Beats 4.4 m ISS/Axiom modules on volume per tonne by ~1.9x due to D^2 volume scaling; costs 1.81 t vs welded Starship bay in exchange for modular swaps",
    "Assumes 304L pressure-vessel wall thickness sized for 1 atm differential + launch loads",
    {"vol_m3": round(vol_pod, 1), "vpt_pod": round(vpt_outfitted, 2), "vpt_iss_destiny": round(vpt_iss_destiny, 2)})

# Job 2: Escape pods that shoot out and deploy (, , , )
# Launch abort (6 g on 25 t crew pod): F = 1,471 kN, 5 s burn (~294 m/s) at 240 s Isp -> m_prop = 25*(exp(294/(240*9.81))-1) = 3.33 t + 1.4 t motors + 1.1 t chutes/shield = 5.83 t abort hardware
m_abort_prop = 25.0 * (math.exp(294.0 / (240.0 * G0)) - 1.0)  # 3.33 t
m_abort_tot = m_abort_prop + 1.4 + 1.1  # 5.83 t
add("Pod Job 2: Launch Abort & Escape", "Escape pods that shoot out and deploy (launch abort + orbital/Mars quick escape)",
    ";;;;61.txt", "mixed",
    f"Full-ascent launch abort for a 25 t crew pod adds {m_abort_tot:.1f} t ({m_abort_prop:.1f} t prop + 2.5 t thrusters/chutes). Beats Starship on crew survival (Starship has NO launch abort system) and beats Dragon (12.5 t for 4 to 7 crew) / Orion LAS (7.3 t tower for 4 crew) on abort mass per person when carrying >=15 crew; loses on payload mass (-5.8 t) if Starship flies uncrewed. On-orbit/Mars shoot-out needs only ~0.1 t pushers.",
    "SpaceX Crew Dragon SuperDraco (4.3 g, 12.5 t, 4 to 7 crew; SpaceX), NASA Orion LAS (11.5 g, 7.3 t tower, 4 crew; NASA), and Starship (no abort)",
    "Wins on crew safety vs Starship (which has no abort) and wins on abort mass per astronaut vs Dragon/Orion for >=15 crew; loses on uncrewed cargo flights",
    "First-order 6 g / 5 s abort rocket equation; pad-abort aero stability of 9 m blunt cylinder needs wind-tunnel test",
    {"abort_mass_t": round(m_abort_tot, 2), "abort_prop_t": round(m_abort_prop, 2)})

# Job 3: Leg-pad pods joining into Catcher V2 with Starlink + self-driving guidance (, , , 53.txt)
add("Pod Job 3: Self-Assembling Catcher", "Leg-pad pods joining into Catcher V2 with Starlink + self-driving precision guidance",
    ";;;;53.txt", "mixed",
    "Six 3 t leg-pad pods (18 t on Trip 1) using optical/Starlink FSD terminal guidance (<15 m CEP) crawl/lock into Catcher V2 with screw-jack lowering. Breaks even vs 4.5 t/ship Starship landing legs at Flight 4 and saves +27 t over 10 flights while raising nozzles off raw regolith. Loses for 1 to 3 one-off landings.",
    "Starship deployable landing legs (4.5 t/ship on raw dirt) and conventional sintered/concrete pad construction (>50 t heavy equipment)",
    "Breaks even at 4.0 flights at one base; beats legs for any permanent Mars/Moon base (>=5 flights) and beats heavy concrete pad builders on Trip-1 mass",
    "Requires Mars Starlink relay (or optical terrain-relative navigation like Perseverance TRN) and autonomous auger anchoring",
    {"catcher_t": 18.0, "legs_t": 4.5, "breakeven_flights": 4.0})

# Job 4: Fuel-hold pods + storing propellant as GAS and liquefying in orbit () — BE HONEST!
# Storing 100 t of O2/CH4 (78 t O2 + 22 t CH4) as 300 bar gas at 300 K in aerospace COPVs (PV/W = 25 km, SF=1.5):
# O2 at 300 bar, 300 K: rho ~ 410 kg/m3 -> m_tank/m_O2 = 1.5*(30e6/410)/(25000*9.81) = 0.447 -> 34.9 t tank
# CH4 at 300 bar, 300 K: rho ~ 215 kg/m3 -> m_tank/m_CH4 = 1.5*(30e6/215)/(25000*9.81) = 0.854 -> 18.8 t tank
# Total COPV tank mass for 100 t gas = 53.7 t (plus ~8 t manifolds/valves = 61.7 t vs ~5.0 t liquid cryo tank = 12.3x heavier!)
# Plus orbital liquefaction plant for 100 t in 30 days: ~370 to 400 kW continuous solar (~1,000 m2, ~2.5 t array + ~8 t cryocoolers/radiators = +10.5 t)!
# Total gas-storage penalty per 100 t prop = +67.2 t dead mass!
m_copv_100t = 78.0 * (1.5 * (30e6/410.0) / (25000.0*G0)) + 22.0 * (1.5 * (30e6/215.0) / (25000.0*G0)) + 8.0  # 61.7 t
m_liq_plant = 10.5  # t (400 kW solar + cryocoolers + radiators for 30-day liquefaction)
m_cryo_100t = 5.0 + 1.2  # 5 t cryo tank + 1.2 t ZBO boil-off cryocooler (~15 kW)
gas_penalty_100t = (m_copv_100t + m_liq_plant) - m_cryo_100t  # +66.0 t!
add("Pod Job 4: Gas vs Cryo Fuel Pods", "Fuel-hold pods storing propellant as 300 bar gas and liquefying in orbit ()",
    "", "loses",
    f"Gas storage loses heavily on tank mass and power. Storing 100 t O2/CH4 at 300 bar needs {m_copv_100t:.1f} t of COPV tanks + {m_liq_plant:.1f} t of 400 kW liquefaction hardware = {m_copv_100t+m_liq_plant:.1f} t dead mass, vs {m_cryo_100t:.1f} t for liquid cryo tanks + 15 kW ZBO boil-off cooler (+{gas_penalty_100t:.1f} t penalty per 100 t prop, 11.6x heavier). Use CRYOGENIC LIQUID fuel-hold pods instead.",
    "Starship cryogenic liquid orbital refilling + NASA ZBO active boil-off cryocooler (~6.2 t tank+cooler per 100 t prop; NASA CFM)",
    "Cannot break even for bulk propellant: even at 2x stronger carbon fiber (PV/W 50 km), gas tanks + liquefaction still weigh >5x more than cryo liquid tanks",
    "Uses real 300 bar O2/CH4 densities (410 and 215 kg/m3) and aerospace Type-IV/V COPV PV/W = 25 km",
    {"gas_system_t_per_100t": round(m_copv_100t+m_liq_plant, 1), "cryo_system_t_per_100t": round(m_cryo_100t, 1), "penalty_t": round(gas_penalty_100t, 1)})

# Job 5: Battery pod at bottom (engine warmed), cargo middle, liquid fuel top, jettison empties with 180 flip & back ()
# Staging gain: burning 600 t from top liquid fuel-hold pods (20 t dry), jettisoning empty pod in zero-g coast, then burning remaining 600 t:
# Mars cargo jumps from 154.5 t -> staged_deep_space_cargo(600, 600, 20.0, 100.0, 370.0, 6100.0) = 179.4 t (+24.9 t)!
# 180 flip + back in zero-g coast: ~1.5 t RCS prop, ~0 m/s gravity loss (vs ~10 m/s if done during ascent). Forward spring ejection avoids flip (~0.1 t).
# Bottom battery pod warmed by engine heat: saves ~5 kg survival heaters, adds ~40 kg soakback shield (-35 kg net), improves aft CG stability.
c_mars_base = deep_space_cargo(1200.0, 120.0, 370.0, 6100.0)  # 154.5 t
c_mars_staged = staged_deep_space_cargo(600.0, 600.0, 20.0, 100.0, 370.0, 6100.0)  # 179.4 t (+24.9 t!)
add("Pod Job 5: Layout, Flip & Staging", "Battery pod at bottom (engine warmed), cargo middle, liquid fuel top, jettison empty pods (180 flip & back)",
    "", "mixed",
    f"Jettisoning a 20 t empty liquid fuel-hold pod mid-mission boosts Mars cargo from {c_mars_base:.1f} t to {c_mars_staged:.1f} t (+{c_mars_staged-c_mars_base:.1f} t, classic drop-tank staging win), at the cost of expending or parking the empty pod instead of full ship reuse. A 180-degree flip and back costs ~1.5 t RCS prop in coast (forward spring separation costs 0.1 t and skips the flip). Engine-warmed bottom battery pod is net -35 kg (shielding vs heaters) but helps aft reentry CG.",
    "Starship fully reusable single-stage ship (154.5 t Mars) and conventional drop-tank / Centaur staging",
    "Wins +25 t payload whenever expending or orbit-parking empty fuel pods is acceptable; loses on hardware reuse cost vs fully reusable Starship unless parked pods become orbital depots",
    "Rocket equation staging with 20 t jettisoned top-pod dry mass; assumes liquid cryo pods (not gas)",
    {"mars_base_t": round(c_mars_base, 1), "mars_staged_t": round(c_mars_staged, 1), "staging_gain_t": round(c_mars_staged-c_mars_base, 1)})

# Job 6: Arms tossing pods ()
# 25 t pod tossed at 0.5 m/s -> kinetic energy 3.1 kJ, recoil on 125 t ship = 0.1 m/s; heavy-duty arm mass ~1.5 t vs 50 kg spring/pneumatic pusher
add("Pod Job 6: Arms Tossing Pods", "Ship/Spider robotic arms tossing pods for deployment ()",
    "", "mixed",
    "In microgravity, tossing a 25 t pod at 0.5 m/s needs only 3.1 kJ and imparts 0.1 m/s recoil to a 125 t ship. Dedicated tossing arms (~1.5 t) lose heavily on mass vs standard spring/pneumatic pushers (~0.05 t) for simple separation, but win when construction arms are already carried for Catcher assembly and avoid thruster plume impingement near the hull.",
    "Standard spring/pneumatic Payload Attach Fitting (PAF, ~50 kg) and Canadarm2/3 robotic berthing (~1.8 t; NASA/MDA)",
    "About even / useful bonus if construction arms are already aboard; loses by ~1.45 t if added solely for pod ejection",
    "Rigid-body momentum conservation; flexible-arm structural dynamics not modeled")

# ==============================================================================
# PART 2: WHOLE SHIP TOGETHER BUILT TO MAXIMIZE PAYLOAD vs STARSHIP (LEO, MARS, MOON)
# ==============================================================================
# Baseline Starship Block 3 (calibrated from t03-review-b):
# LEO = 100.0 t | Mars = 154.5 t | Moon = 100.4 t
leo_ss  = leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 120.0, 35.0, 365.0, DV_LEO_CAL)
mars_ss = deep_space_cargo(1200.0, 120.0, 370.0, 6100.0)
moon_ss = deep_space_cargo(900.0, 120.0, 370.0, 5900.0)

# Whole-Ship Config 1: FULLY REUSABLE (closed-overlap hull nozzle +2.0 t / +6 s vac Isp / -20 m/s drag + 2 push-and-twist rings +1.81 t + Catcher V2 leg-free -4.5 t on Mars/Moon)
leo_c1  = leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 120.0 + 2.0 + 1.81, 35.0, 371.0, DV_LEO_CAL - 20.0)
mars_c1 = deep_space_cargo(1200.0, 120.0 + 2.0 + 1.81 - 4.5, 376.0, 6100.0)  # +6 s vac Isp from hull nozzle + leg-free Catcher V2!
moon_c1 = deep_space_cargo(900.0,  120.0 + 2.0 + 1.81 - 4.5, 376.0, 5900.0)

# Whole-Ship Config 2: MAX-PAYLOAD STAGED (same hull nozzle + twist rings + Catcher V2 + jettisoning 20 t empty liquid fuel-hold pod mid-mission!)
# For LEO: dropping 18 t empty fuel-pod section at staging (dry 123.81 -> 105.81 t at orbit insertion)
leo_c2  = leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 120.0 + 2.0 + 1.81 - 18.0, 35.0, 371.0, DV_LEO_CAL - 20.0)
mars_c2 = staged_deep_space_cargo(600.0, 600.0, 20.0, (120.0 + 2.0 + 1.81 - 4.5) - 20.0, 376.0, 6100.0)
moon_c2 = staged_deep_space_cargo(450.0, 450.0, 20.0, (120.0 + 2.0 + 1.81 - 4.5) - 20.0, 376.0, 5900.0)

# Whole-Ship Config 3: SAME SHIP WITH GAS PROPELLANT STORAGE () — loses heavily!
# 100 t gas penalty = +66.0 t -> for 1500 t LEO ship, gas tank mass exceeds entire ship payload (payload < 0 t!).
# Even storing just 20% (240 t) of Mars prop as 300 bar gas adds +158 t dead mass -> Mars payload drops to ~0 t (negative)!
mars_c3_20pct_gas = deep_space_cargo(1200.0, 120.0 + 158.4, 370.0, 6100.0)

add("Whole Ship (Max Payload)", "Whole Ship Config 1: Fully reusable modular ship (hull nozzle + twist rings + Catcher V2, liquid cryo)",
    ";;;61.txt;53.txt", "mixed",
    f"LEO reusable: {leo_c1:.1f} t vs {leo_ss:.1f} t Starship Block 3 ({leo_c1-leo_ss:+.1f} t). Mars Trip-2+ (leg-free Catcher V2): {mars_c1:.1f} t vs {mars_ss:.1f} t ({mars_c1-mars_ss:+.1f} t). Moon Trip-2+: {moon_c1:.1f} t vs {moon_ss:.1f} t ({moon_c1-moon_ss:+.1f} t). Wins across all three destinations IF the closed-overlap lampshade reentry skirt seal survives Mach 25 and delivers +6 s vac Isp.",
    "SpaceX Starship Block 3 calibrated baseline (100.0 t LEO, 154.5 t Mars, 100.4 t Moon; SpaceX public specs)",
    "Beats Starship fully reusable ONLY if closed-overlap hull nozzle hits >= +4 s net vac Isp and skirt/ring seals survive Mach 25 reentry",
    "Depends on unverified Mach 25 arc-jet seal life for slide-down skirt and twist-lock ring seams",
    {"leo_t": round(leo_c1,1), "mars_t": round(mars_c1,1), "moon_t": round(moon_c1,1)})

add("Whole Ship (Max Payload)", "Whole Ship Config 2: Max-payload staged modular ship (hull nozzle + jettisoned 20 t liquid fuel pod + Catcher V2)",
    ";;;61.txt;53.txt", "wins",
    f"LEO: {leo_c2:.1f} t vs {leo_ss:.1f} t ({leo_c2-leo_ss:+.1f} t). Mars: {mars_c2:.1f} t vs {mars_ss:.1f} t ({mars_c2-mars_ss:+.1f} t). Moon: {moon_c2:.1f} t vs {moon_ss:.1f} t ({moon_c2-moon_ss:+.1f} t). Delivers +24 to +33 t more payload than Starship Block 3 by combining hull-nozzle Isp, Catcher V2 leg removal, and drop-pod staging (trade-off: dropped fuel pod is expended or parked in orbit rather than landed intact).",
    "SpaceX Starship Block 3 fully reusable baseline (100.0 t LEO, 154.5 t Mars, 100.4 t Moon)",
    "Wins decisively on single-mission payload tonnage; trades full-ship reusability for +25 to +33 t extra cargo per launch",
    "Assumes liquid cryo fuel pods (not gas) and verified closed-overlap hull nozzle",
    {"leo_t": round(leo_c2,1), "mars_t": round(mars_c2,1), "moon_t": round(moon_c2,1)})

add("Whole Ship (Max Payload)", "Whole Ship Config 3: Modular ship using 300 bar gas propellant storage ()",
    "", "loses",
    f"Loses severely. Storing even 20% (240 t) of Mars propellant as 300 bar gas adds 158.4 t of COPV tanks and liquefaction gear, collapsing Mars payload to {mars_c3_20pct_gas:.1f} t (negative / impossible) vs {mars_ss:.1f} t Starship.",
    "SpaceX Starship cryogenic liquid propellant tanks (154.5 t Mars)",
    "Cannot reach positive payload with bulk high-pressure gas storage",
    "Real 300 bar gas density and PV/W = 25 km COPV physics",
    {"mars_20pct_gas_t": round(mars_c3_20pct_gas, 1)})

add("Whole Ship (Max Payload)", "Whole Ship Config 4: Modular ship with the unmeasured lighter hull/heat-shield materials (Bundle 09 / new mats)",
    ";;61.txt", "depends on an unmeasured property",
    "Not scored. Every 10 t of ship dry-mass reduction adds ~+10 t to LEO, Mars, and Moon payload. Requires measured cryogenic + 1,400 K coupon strength and arc-jet testing.",
    "Cold-worked 304L stainless steel + silica heat-shield tiles (Starship Block 3)",
    "Break-even: must beat 304L stainless strength-to-weight from 90 K to 1,400 K at equal or lower reuse cost",
    "Zero win or loss assigned until bench material data exists")

json.dump({"starship_baselines": {"leo_t": round(leo_ss,1), "mars_t": round(mars_ss,1), "moon_t": round(moon_ss,1)}, "results": results}, open(f"{work}/raw/pods_whole_ship.json", "w"), indent=2)
print("=== POD JOBS & WHOLE-SHIP PAYLOAD SUMMARY ===")
for r in results:
    print(f"  [{r['outcome']:33s}] {r['section']:31s} | {r['key_result'][:115]}")
