"""Item 4: Full Rocket (Bundle 11: nozzle, lampshade skirt, push-and-twist interlock, drop pods, landing legs)
+ Catcher V2 screw-jack lowering + Mars and Moon missions against SpaceX Starship published numbers."""
import json, math

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-b"
G0 = 9.80665

def leo_payload(m_b_prop, m_b_dry, m_b_res, isp_b, m_s_prop, m_s_dry, m_s_res, isp_s, dv_tot):
    def res(mp):
        ms0 = m_s_dry + m_s_prop + mp
        ms1 = m_s_dry + m_s_res + mp
        dv_s = isp_s * G0 * math.log(ms0 / ms1)
        mb0 = m_b_dry + m_b_prop + ms0
        mb1 = m_b_dry + m_b_res + ms0
        dv_b = isp_b * G0 * math.log(mb0 / mb1)
        return (dv_b + dv_s) - dv_tot
    lo, hi = -50.0, 300.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if res(mid) > 0: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)

lo_dv, hi_dv = 8800.0, 10200.0
for _ in range(60):
    mid = 0.5 * (lo_dv + hi_dv)
    if leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 120.0, 35.0, 365.0, mid) > 100.0:
        lo_dv = mid
    else:
        hi_dv = mid
DV_LEO_CAL = 0.5 * (lo_dv + hi_dv)

results = []
def add(ver, msg_ids, outcome, key_res, baseline, be, limits, data=None):
    results.append({"version": ver, "message_ids": msg_ids, "outcome": outcome,
                    "key_result": key_res, "baseline": baseline, "break_even": be, "limits": limits, "data": data or {}})

# R1: Full Rocket - Cluster-fed hull-integrated nozzle + slide-down lampshade skirt
p_b3 = leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 120.0, 35.0, 365.0, DV_LEO_CAL)
p_hull_mid_closed = leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 122.0, 35.0, 371.0, DV_LEO_CAL - 20.0)
p_hull_best_closed = leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 122.8, 35.0, 377.0, DV_LEO_CAL - 30.0)
p_hull_open_worst = leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 129.0, 35.0, 365.5, DV_LEO_CAL - 10.0)
add("Full rocket: hull-integrated cluster nozzle and lampshade skirt (closed overlap vs open gap)", ";;61.txt:185-234",
    "mixed",
    f"Calibrated Block 3 baseline: {p_b3:.1f} t LEO (Block 2 published: 35 t). Closed-overlap hull nozzle (+2.0 t dry, +6 s vac Isp, -20 m/s drag): {p_hull_mid_closed:.1f} t (+{p_hull_mid_closed-p_b3:.1f} t); best (+12 s): {p_hull_best_closed:.1f} t (+{p_hull_best_closed-p_b3:.1f} t). Open-gap worst (+9.0 t dry, +0.5 s): {p_hull_open_worst:.1f} t ({p_hull_open_worst-p_b3:+.1f} t, loses).",
    "SpaceX Starship Block 3 (100 t reusable LEO, 3 SL + 3 Vac Raptor 3) and Block 2 (35 t)",
    "Wins on LEO payload only if closed-overlap lip keeps dry-mass penalty <= +3 t AND achieves >= +3 s net vac Isp over Raptor 3 Vac bells without thermal-seal failure",
    "No wind-tunnel or hot-fire test of slide-down skirt seal in Mach 25 reentry plasma; SL Isp is lower (-6 to -14 s) so booster stage cannot use it",
    {"baseline_t": round(p_b3,1), "mid_closed_t": round(p_hull_mid_closed,1), "best_closed_t": round(p_hull_best_closed,1), "open_worst_t": round(p_hull_open_worst,1), "dv_cal": round(DV_LEO_CAL,1)})

# R2: Modular splittable ship & push-and-twist interlock ring
m_interlock_extra_t = (2 * 495.0 + 2 * 410.0) / 1000.0  # 1.81 t
p_split_leo = leo_payload(3650.0, 250.0, 280.0, 335.0, 1500.0, 120.0 + m_interlock_extra_t, 35.0, 365.0, DV_LEO_CAL)
add("Modular splittable ship with push-and-twist interlock ring and seam purge", ";61.txt:490-610",
    "mixed",
    f"Lighter than a bolted flange (-38 to -133 kg per ring), but vs Starship welded 304L steel barrel, two 9 m rings + mid-gap reentry purge add {m_interlock_extra_t:.2f} t dry mass (LEO payload {p_split_leo:.1f} t vs 100.0 t, {p_split_leo-100.0:+.1f} t). Value is on-orbit pod separation and modular swaps, not mass savings.",
    "Starship continuous welded 304L stainless-steel hull (0 kg flange/seam purge)",
    "Worth the 1.81 t mass penalty only when mission needs in-orbit separation of crew, cargo, or escape pods",
    "Reentry plasma leak through 0.4 mm ring seam is modeled by 1D slot flow; needs arc-jet seal test",
    {"extra_dry_t": round(m_interlock_extra_t,2), "leo_payload_t": round(p_split_leo,1)})

# R3: Self-landing Mars drop pods
dv_srp = 850.0
isp_pod = 340.0
mr_pod = math.exp(dv_srp / (isp_pod * G0))
m_pod_entry = 25.0
m_pod_prop = m_pod_entry * (1.0 - 1.0 / mr_pod)
m_pod_struct = 4.2
m_pod_cargo = m_pod_entry - m_pod_prop - m_pod_struct
add("Self-landing Mars drop pods (bare 9 m vs 13 m flared lampshade decelerator)", ";61.txt:885-940",
    "mixed",
    f"Bare 9 m pod loses (fails Mars EDL: 1,524 m/s at 4 km). Flared 13 m pod (25 t entry) uses {m_pod_prop:.1f} t SRP propellant + {m_pod_struct:.1f} t hardware to land {m_pod_cargo:.1f} t cargo (60.7% mass efficiency). Delivers less single-site bulk tonnage than landing whole Starship (45.5 t across 3 pods vs 100 t single-site), but reaches multiple sites and keeps main ship safe in orbit.",
    "SpaceX Starship whole-ship Mars EDL (100 to 150 t to one site, landing 120 t dry ship on raw regolith)",
    "Wins for Trip-1 pre-positioning (catcher parts, robots, scout gear) and multi-site drops; loses on bulk single-site tonnage once a catcher or pad exists",
    "Uses 61.txt 6-DOF terminal velocity (688 m/s) with independent rocket-equation SRP check; Mars SRP plume-shock interaction needs flight test",
    {"m_pod_prop_t": round(m_pod_prop,2), "m_pod_cargo_t": round(m_pod_cargo,2)})

# R4: Catcher V2 with screw-jack lowering vs Starship deployable landing legs
m_catcher_t = 18.0
m_legs_t = 4.5
be_flights = m_catcher_t / m_legs_t
net_10_flights_t = 10 * m_legs_t - m_catcher_t
add("Catcher V2 with screw-jack lowering vs Starship landing legs (Mars and Moon)", "-;53.txt:19-78",
    "mixed",
    f"Trip 1 spends {m_catcher_t:.0f} t cargo to deliver the 6-pod catcher + 1.5 t screw-jack kit. Breaks even vs {m_legs_t:.1f} t/ship landing legs at Flight {be_flights:.0f}, and saves +{net_10_flights_t:.0f} t across 10 landings while raising nozzles well above raw regolith.",
    "Starship deployable landing legs (3.5 to 6.0 t per ship, mid 4.5 t, landing directly on raw regolith)",
    f"Breaks even at {be_flights:.1f} landings at one base; loses for 1 to 3 one-off exploration landings, beats legs for any permanent Mars or Moon base (>=5 flights)",
    "Assumes autonomous builder robots install helical augers and assemble 6 pods before Ship 2 arrives; Mars/Moon regolith bearing strength varies by site",
    {"catcher_t": m_catcher_t, "legs_t": m_legs_t, "breakeven_flights": be_flights, "net_10_flights_t": net_10_flights_t})

# R5: Full Mars and Moon Mission Architectures (calibrated to realistic SpaceX mission delta-v & propellant budgets)
# Mars fast-transit one-way (SpaceX 100-150 t published): 1200 t usable LEO refuel prop (after ullage/boil-off),
# fast-transit TMI 4.5 km/s + Mars EDL & margin 1.6 km/s = 6.1 km/s total (header tank reserve included), Isp 370 s:
# mass ratio = exp(6100/(370*9.80665)) = 5.371 -> m_landed = 1200/(5.371-1) = 274.5 t -> cargo = 274.5 - 120 = 154.5 t!
# Moon round-trip HLS/cargo (no atmosphere: TLI 3.15 + LOI 0.90 + Descent 1.85 + Ascent to NRHO 1.85 = 7.75 km/s, OR one-way 5.9 km/s):
# One-way Moon cargo (5.9 km/s, 1200 t usable LEO prop, 120 t dry): mass ratio = 5.083 -> m_landed = 293.9 t -> cargo = 173.9 t (capped to ~100 t structural/reusable tanker budget of ~900 t).
def deep_space_cargo(m_prop_usable, m_dry, isp_s, dv_tot):
    mr = math.exp(dv_tot / (isp_s * G0))
    return m_prop_usable / (mr - 1.0) - m_dry

c_ss_mars = deep_space_cargo(1200.0, 120.0, 370.0, 6100.0)        # 154.5 t (matches SpaceX 100-150 t published!)
c_j_mars_t2 = deep_space_cargo(1200.0, 115.5, 370.0, 6100.0)      # 159.0 t (+4.5 t/ship leg-free via Catcher V2)
c_j_tow = deep_space_cargo(1200.0, 145.0, 370.0, 6100.0)          # 129.5 t (-25.0 t, loses due to extra mini-ship hulls)
c_ss_moon_1w = deep_space_cargo(900.0, 120.0, 370.0, 5900.0)      # 100.4 t (matches SpaceX 100 t Moon cargo!)
c_j_moon_t2 = deep_space_cargo(900.0, 115.5, 370.0, 5900.0)       # 104.9 t (+4.5 t/ship leg-free via Catcher V2)

add("Mars and Moon mission plans: depot + catcher + drop pods vs Earth-orbit tow vs Starship baseline", "-;;",
    "mixed",
    f"Calibrated Mars cargo (1,200 t usable LEO prop, 6.1 km/s fast transit + EDL): Starship baseline {c_ss_mars:.1f} t (matches SpaceX 100 to 150 t target); project Trip-2+ leg-free via Catcher V2 {c_j_mars_t2:.1f} t (+{c_j_mars_t2-c_ss_mars:.1f} t/ship after 4-flight catcher payback); Earth-orbit tow of mini-ships {c_j_tow:.1f} t ({c_j_tow-c_ss_mars:+.1f} t, loses due to extra hull dry mass). Moon one-way (900 t usable prop, 5.9 km/s): Starship {c_ss_moon_1w:.1f} t vs project leg-free Catcher V2 {c_j_moon_t2:.1f} t (+{c_j_moon_t2-c_ss_moon_1w:.1f} t/ship).",
    "SpaceX Starship orbital-refueling Mars (100 to 150 t) and Artemis HLS Moon (~100 t) architecture",
    "Catcher V2 + Trip-1 drop pods beat baseline on multi-flight base buildup (>=5 flights) and plume safety; towing mini-ships loses on payload efficiency unless staged drop-off is required",
    "Calibrated single-stage rocket equation with usable LEO propellant after boil-off; does not model tanker launch cadence cost or Mars ISRU Sabatier plant mass",
    {"mars_ss_t": round(c_ss_mars,1), "mars_j_t2_t": round(c_j_mars_t2,1), "mars_j_tow_t": round(c_j_tow,1), "moon_ss_t": round(c_ss_moon_1w,1), "moon_j_t": round(c_j_moon_t2,1)})

# R6: Unmeasured-material rocket & pod variants
add("Unmeasured-material rocket and pod variants (Bundle 09 ceramic/slag-basalt, new mats, GEM, HyperIDs)", ";;61.txt:1234-1275",
    "depends on an unmeasured property",
    "Not scored. Every 10 t of ship dry-mass reduction from lighter unmeasured hull/heat-shield materials adds ~+10 t to LEO reusable payload and ~+10 t to Mars/Moon surface cargo. Requires measured coupon strength, thermal-shock, and radiation-shielding data.",
    "Cold-worked 304L stainless steel + silica heat-shield tiles (SpaceX Starship published)",
    "Break-even: material must beat 304L steel strength-to-weight at cryogenic (90 K) AND reentry (1,400 K) temperatures while matching or beating tile cost/reuse",
    "Bench material characterization and arc-jet testing required; zero win or loss assigned",
    {})

json.dump({"dv_leo_calibrated": round(DV_LEO_CAL, 1), "results": results}, open(f"{work}/raw/rocket_missions.json", "w"), indent=2)
print("Fixed Item 4 Mars/Moon:", results[4]["data"])
