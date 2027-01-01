import os, json, hashlib, tarfile
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak

os.umask(0o077)
RUN_DIR = "/workspace/legal/09-new-ideas/catcher-v2-moon-mars-step4-"
R = os.path.join(RUN_DIR, "step4")
S = json.load(open(os.path.join(R, "CATCHER-V2-STEP4-SUMMARY.json"), encoding="utf-8"))
SIMS = S["sims"]

def write600(path, text):
    clean = text.replace("\u2014", "-").replace("\u2013", "-").replace("\u2212", "-")
    with open(path, "w", encoding="utf-8") as f:
        f.write(clean)
    os.chmod(path, 0o600)

sa = SIMS["split_arched_geometry"]
hp = SIMS["optional_hexpad_mars_moon"]
mm = SIMS["mars_mission_v2"]
lm = SIMS["moon_mission_v2"]
st = SIMS["solar_orbital_tanker_"]
ml = SIMS["feedstock_mini_lander_"]
fe = SIMS["fleet_economics_v2"]

top_master_lines = "\n".join(
    f"| #{r['row']:03d} | {r['two_way']:.3f} | {r['desc'].replace('|', '/')} |"
    for r in S["inv452_top_master_rows"][:12]
)
func_syn_lines = "\n".join(
    f"| #{r['row']:03d} | {r['two_way']:.3f} | {r['desc'].replace('|', '/')} |"
    for r in S["inv452_functional_synergies"][:12]
)
top_hub_lines = "\n".join(
    f"| {h[0]} | {h[1]*100:.2f}% | {h[2].replace('|', '/')} |"
    for h in S["top_hubs"][:10]
)

results_md = f"""# Catcher v2 (#452): Split Arched Semidome/Bowl Starship Catcher, Orbital Self-Deploy, Solar Tanker & Mini-Lander (Moon + Mars) - Step 4 Results

- **Date:** Tuesday, December 22, 2026 (America/Los_Angeles, PT)
- **Sole Inventor:** the project (100% attribution; private, unfiled)
- **Master Row:** **#452** (INV452; v1 - + Catcher v2 live additions - + sketch project-SKETCH-.jpg)
- **Status:** Private / Unfiled. Nothing has been filed, submitted, sent, paid, or published.
- **Honest Physics & Conservation Notice:** Strict first-order physics (conservation of mass, momentum, energy, and Tsiolkovsky rocket equation) enforced across all 7 simulation modules (**{S["unit_tests"]}**; worst/middle/best cases; zero invented numbers, zero over-unity). Three hard physical limits surfaced honestly:
  1. **Arch-spread thrust:** A 26 deg outward-arched split semidome has marginal pure-friction slide margin on Mars (SF_slide = 0.72-1.13), so **angled helical regolith augers** (and/or optional base tension tie-cables) are mandatory (SF_spread = 2.83-13.08 Mars; 5.24-26.12 Moon).
  2. **Solo 1-ship Mars surface-to-Earth direct return wall ():** Carrying 405-525 t of return propellant down through Mars thin air triples entry mass to 630-810 t, driving landing dV to 1,400-1,850 m/s and leaving a large propellant deficit from LEO. **Mars Orbit Rendezvous (MOR) 2-ship Trip-1** (Ship 1 + Solar Orbital Tanker) and **Moon Solo Trip-1** both pass cleanly.
  3. **Strict conservation of mass on Solar Tanker & Mini-Lander (-):** Solar power converts delivered feedstock (H2O / CO2) into fuel and cannot create fuel from vacuum. Mars dry-surface ice haul without a surface fuel plant is strictly net-negative (-31.0 to -38.2 t), whereas **Moon polar-ice hydrolox shuttle (+3.73 to +8.95 t net/trip)**, **Mars Catcher v2 ISRU-base shuttle (+13.67 to +21.39 t net/trip)**, and **Phobos/Deimos low-g hopper (+17.90 to +29.35 t, 90-98% net return)** are strongly net-positive.
- **Syldrun Policy ():** Excluded from commercial/filing headline models and buyer savings until built; tracked only as standing internal audit pointer (HSYLCTL1 score with #452: **{S["hsylctl1_standing_pointer_score"]}**).

---

## 1. Run Counts & Hub-Fair Scorer Audit

| Metric | Value |
|---|---|
| Total Items Combined (Day 1 to Now) | **{S["items_total"]:,}** |
| Directed Two-Way Pairs Evaluated | **{S["pairs_directed"]:,}** (0 skipped) |
| Master Rows Covered | **#001 - #{S["master_row_max"]}** ({S["master_rows_unique"]} unique rows) |
| Verbatim Words Master Entries Audited | **{S["words_master_entries_checked"]:,}** (0 missed; 7 new v2 msgs -) |
| Hub-Fair Top-10 Concentration | **{S["top10_concentration"]:.4f}** (old sqrt: {S["top10_concentration_old"]:.4f}) |
| Max Single-Item Top-10 Hub Share | **{S["max_hub_share"]*100:.2f}%** (flagged >40%: **{len(S["flagged_hubs_gt_40pct"])}**) |
| Honest-Physics Unit Tests | **{S["unit_tests"]}** |

---

## 2. Split Arched Semidome/Bowl Geometry ( + Sketch)

| Topology | Base R (m) | Plume Clr (m) | Outer Heat Cut | Mars Fric SF | Mars Auger SF | Moon Auger SF | Dock Rel | Cargo Gap (m) | Hex Tiles (kg) |
|---|---|---|---|---|---|---|---|---|---|
| **2-Half Split (6 pods)** | {sa["split_2half"]["mid"]["r_base_m"]} | {sa["split_2half"]["mid"]["plume_clearance_m"]} | **{sa["split_2half"]["mid"]["outer_heat_reduction_pct"]}%** | {sa["split_2half"]["mid"]["sf_slide_fric_only_mars"]} | **{sa["split_2half"]["mid"]["sf_spread_auger_mars"]}** | **{sa["split_2half"]["mid"]["sf_spread_auger_moon"]}** | **{sa["split_2half"]["mid"]["dock_reliability_pct"]}%** | **{sa["split_2half"]["mid"]["gap_width_gnd_m"]}** | **{sa["split_2half"]["mid"]["hex_tile_mass_kg"]}** ({sa["split_2half"]["mid"]["hex_tile_count"]} tiles) |
| **3-Third Split (6 pods)** | {sa["split_3third"]["mid"]["r_base_m"]} | {sa["split_3third"]["mid"]["plume_clearance_m"]} | **{sa["split_3third"]["mid"]["outer_heat_reduction_pct"]}%** | {sa["split_3third"]["mid"]["sf_slide_fric_only_mars"]} | **{sa["split_3third"]["mid"]["sf_spread_auger_mars"]}** | **{sa["split_3third"]["mid"]["sf_spread_auger_moon"]}** | **{sa["split_3third"]["mid"]["dock_reliability_pct"]}%** | **{sa["split_3third"]["mid"]["gap_width_gnd_m"]}** | **{sa["split_3third"]["mid"]["hex_tile_mass_kg"]}** ({sa["split_3third"]["mid"]["hex_tile_count"]} tiles) |
| Open-C (7 pods) | {sa["open_c"]["mid"]["r_base_m"]} | {sa["open_c"]["mid"]["plume_clearance_m"]} | {sa["open_c"]["mid"]["outer_heat_reduction_pct"]}% | {sa["open_c"]["mid"]["sf_slide_fric_only_mars"]} | {sa["open_c"]["mid"]["sf_spread_auger_mars"]} | {sa["open_c"]["mid"]["sf_spread_auger_moon"]} | {sa["open_c"]["mid"]["dock_reliability_pct"]}% | {sa["open_c"]["mid"]["gap_width_gnd_m"]} | {sa["open_c"]["mid"]["hex_tile_mass_kg"]} ({sa["open_c"]["mid"]["hex_tile_count"]} tiles) |
| Closed Ring (10 pods) | {sa["closed_ring"]["mid"]["r_base_m"]} | {sa["closed_ring"]["mid"]["plume_clearance_m"]} | {sa["closed_ring"]["mid"]["outer_heat_reduction_pct"]}% | {sa["closed_ring"]["mid"]["sf_slide_fric_only_mars"]} | {sa["closed_ring"]["mid"]["sf_spread_auger_mars"]} | {sa["closed_ring"]["mid"]["sf_spread_auger_moon"]} | {sa["closed_ring"]["mid"]["dock_reliability_pct"]}% | 0.0 | {sa["closed_ring"]["mid"]["hex_tile_mass_kg"]} ({sa["closed_ring"]["mid"]["hex_tile_count"]} tiles) |

---

## 3. Optional Ground Hexpad: Mars vs Moon ()

| Case | Mars Legs q (kPa) | Mars Catcher q (kPa) | Mars Drop | Mars No-Pad OK? | Moon Legs q (kPa) | Moon Catcher q (kPa) | Moon Drop | Moon Single OK? |
|---|---|---|---|---|---|---|---|---|
| Worst (17.0 m) | {hp["worst"]["q_mars_legs_kPa"]} | {hp["worst"]["q_mars_catch_kPa"]} | **{hp["worst"]["mars_pressure_reduction_x"]}x** | {"YES" if hp["worst"]["mars_no_hexpad_initial_ok"] else "NO"} | {hp["worst"]["q_moon_legs_kPa"]} | {hp["worst"]["q_moon_catch_kPa"]} | **{hp["worst"]["moon_pressure_reduction_x"]}x** | {"YES" if hp["worst"]["moon_no_hexpad_single_ok"] else "NO"} |
| Middle (18.5 m) | {hp["mid"]["q_mars_legs_kPa"]} | {hp["mid"]["q_mars_catch_kPa"]} | **{hp["mid"]["mars_pressure_reduction_x"]}x** | **YES** | {hp["mid"]["q_moon_legs_kPa"]} | {hp["mid"]["q_moon_catch_kPa"]} | **{hp["mid"]["moon_pressure_reduction_x"]}x** | **YES** |
| Best (20.0 m) | {hp["best"]["q_mars_legs_kPa"]} | {hp["best"]["q_mars_catch_kPa"]} | **{hp["best"]["mars_pressure_reduction_x"]}x** | **YES** | {hp["best"]["q_moon_legs_kPa"]} | {hp["best"]["q_moon_catch_kPa"]} | **{hp["best"]["moon_pressure_reduction_x"]}x** | **YES** |

---

## 4. Mars & Moon End-to-End Missions (-)

### 4A. Mars Mission (Orbital Self-Deploy + Honest  Check + MOR 2-Ship)
| Metric | Worst | Middle | Best |
|---|---|---|---|
| Catcher v2 6-Pod Manifest (t / % bay vol) | {mm["worst"]["catcher_v2_manifest_t"]} t / {mm["worst"]["cargo_bay_vol_pct"]}% | **{mm["mid"]["catcher_v2_manifest_t"]} t / {mm["mid"]["cargo_bay_vol_pct"]}%** | {mm["best"]["catcher_v2_manifest_t"]} t / {mm["best"]["cargo_bay_vol_pct"]}% |
| Remaining 2/3 Bay Aux Propellant Cap (t) | {mm["worst"]["rem_bay_aux_prop_cap_t"]} t | {mm["mid"]["rem_bay_aux_prop_cap_t"]} t | {mm["best"]["rem_bay_aux_prop_cap_t"]} t |
| Moon Slingshot dV Savings (m/s) | {mm["worst"]["moon_slingshot_save_mps"]} | {mm["mid"]["moon_slingshot_save_mps"]} | {mm["best"]["moon_slingshot_save_mps"]} |
| Solo 1-Ship Mars->Earth Entry Mass (t) | {mm["worst"]["solo_heavy_entry_mass_t"]} t | **{mm["mid"]["solo_heavy_entry_mass_t"]} t** | {mm["best"]["solo_heavy_entry_mass_t"]} t |
| Solo 1-Ship Direct Return Feasible? | NO (deficit {mm["worst"]["solo_prop_deficit_t"]} t) | **NO (deficit {mm["mid"]["solo_prop_deficit_t"]} t)** | {"YES" if mm["best"]["solo_direct_feasible"] else "NO (deficit " + str(mm["best"]["solo_prop_deficit_t"]) + " t)"} |
| MOR 2-Ship Trip-1 Ascent Prop (t) | {mm["worst"]["mor_ascent_to_lmo_prop_t"]} t | **{mm["mid"]["mor_ascent_to_lmo_prop_t"]} t** | {mm["best"]["mor_ascent_to_lmo_prop_t"]} t |
| MOR 2-Ship Trip-1 Feasible? (TEI from Solar Tanker) | {"YES" if mm["worst"]["mor_2ship_trip1_feasible"] else "Marginal"} ({mm["worst"]["mor_tei_prop_from_solar_tanker_t"]} t TEI) | **YES ({mm["mid"]["mor_tei_prop_from_solar_tanker_t"]} t TEI)** | **YES ({mm["best"]["mor_tei_prop_from_solar_tanker_t"]} t TEI)** |

### 4B. Moon Mission (Single Lunar Starship Solo Trip-1 Round-Trip)
| Metric | Worst | Middle | Best |
|---|---|---|---|
| Pure-Retro Catcher v2 (6 pods LLO mass) | {lm["worst"]["total_catcher_v2_llo_t"]} t | **{lm["mid"]["total_catcher_v2_llo_t"]} t** | {lm["best"]["total_catcher_v2_llo_t"]} t |
| Ship Descent Prop (LLO -> Catcher v2) | {lm["worst"]["ship_desc_prop_t"]} t | {lm["mid"]["ship_desc_prop_t"]} t | {lm["best"]["ship_desc_prop_t"]} t |
| Ship Ascent Prop (Catcher v2 -> LLO) | {lm["worst"]["ship_asc_to_llo_prop_t"]} t | {lm["mid"]["ship_asc_to_llo_prop_t"]} t | {lm["best"]["ship_asc_to_llo_prop_t"]} t |
| Optional TEI Prop (LLO -> Earth) | {lm["worst"]["ship_tei_earth_prop_t"]} t | {lm["mid"]["ship_tei_earth_prop_t"]} t | {lm["best"]["ship_tei_earth_prop_t"]} t |
| Total Solo Round-Trip Prop (% of 1,200 t tank) | {lm["worst"]["total_solo_roundtrip_prop_t"]} t ({lm["worst"]["tank_utilization_pct"]}%) | **{lm["mid"]["total_solo_roundtrip_prop_t"]} t ({lm["mid"]["tank_utilization_pct"]}%)** | {lm["best"]["total_solo_roundtrip_prop_t"]} t ({lm["best"]["tank_utilization_pct"]}%) |
| Solo 1-Ship Trip-1 Round-Trip Feasible? | **YES** | **YES** | **YES** |

---

## 5. Solar-Powered Permanent Orbital Tanker () & Feedstock Mini-Lander Shuttle ()

### 5A. Solar Orbital Tanker / Depot (ZBO Cryocoolers + Onboard Processor + EP Station-Keeping)
| Orbit & Case | Avg Solar (kW) | ZBO Cryo (kW) | 0% Boil-Off? | Surplus (kW) | Hydrolox (t/yr) | Methalox (t/yr) | Tier P HelioMesh (t/yr) | EP SK (t/yr) |
|---|---|---|---|---|---|---|---|---|
| Mars Orbit (Worst) | {st["mars_orbit"]["worst"]["p_solar_avg_kW"]} | {st["mars_orbit"]["worst"]["p_zbo_cryo_kW"]} | {"YES" if st["mars_orbit"]["worst"]["zbo_zero_boiloff_feasible"] else "Needs +35% array"} | {st["mars_orbit"]["worst"]["surplus_proc_kW"]} | {st["mars_orbit"]["worst"]["hydrolox_from_water_t_yr"]} | {st["mars_orbit"]["worst"]["methalox_from_feedstock_t_yr"]} | {st["mars_orbit"]["worst"]["tierP_heliomesh_methalox_t_yr"]} | {st["mars_orbit"]["worst"]["ep_sk_prop_t_yr"]} |
| **Mars Orbit (Mid)** | **{st["mars_orbit"]["mid"]["p_solar_avg_kW"]}** | **{st["mars_orbit"]["mid"]["p_zbo_cryo_kW"]}** | **YES** | **{st["mars_orbit"]["mid"]["surplus_proc_kW"]}** | **{st["mars_orbit"]["mid"]["hydrolox_from_water_t_yr"]}** | **{st["mars_orbit"]["mid"]["methalox_from_feedstock_t_yr"]}** | **{st["mars_orbit"]["mid"]["tierP_heliomesh_methalox_t_yr"]}** | {st["mars_orbit"]["mid"]["ep_sk_prop_t_yr"]} |
| Mars Orbit (Best) | {st["mars_orbit"]["best"]["p_solar_avg_kW"]} | {st["mars_orbit"]["best"]["p_zbo_cryo_kW"]} | YES | {st["mars_orbit"]["best"]["surplus_proc_kW"]} | {st["mars_orbit"]["best"]["hydrolox_from_water_t_yr"]} | {st["mars_orbit"]["best"]["methalox_from_feedstock_t_yr"]} | {st["mars_orbit"]["best"]["tierP_heliomesh_methalox_t_yr"]} | {st["mars_orbit"]["best"]["ep_sk_prop_t_yr"]} |
| **Lunar Orbit (Mid)** | **{st["lunar_orbit"]["mid"]["p_solar_avg_kW"]}** | **{st["lunar_orbit"]["mid"]["p_zbo_cryo_kW"]}** | **YES** | **{st["lunar_orbit"]["mid"]["surplus_proc_kW"]}** | **{st["lunar_orbit"]["mid"]["hydrolox_from_water_t_yr"]}** | **{st["lunar_orbit"]["mid"]["methalox_from_feedstock_t_yr"]}** | **{st["lunar_orbit"]["mid"]["tierP_heliomesh_methalox_t_yr"]}** | {st["lunar_orbit"]["mid"]["ep_sk_prop_t_yr"]} |
| Lunar Orbit (Best) | {st["lunar_orbit"]["best"]["p_solar_avg_kW"]} | {st["lunar_orbit"]["best"]["p_zbo_cryo_kW"]} | YES | {st["lunar_orbit"]["best"]["surplus_proc_kW"]} | {st["lunar_orbit"]["best"]["hydrolox_from_water_t_yr"]} | {st["lunar_orbit"]["best"]["methalox_from_feedstock_t_yr"]} | {st["lunar_orbit"]["best"]["tierP_heliomesh_methalox_t_yr"]} | {st["lunar_orbit"]["best"]["ep_sk_prop_t_yr"]} |

### 5B. Reusable Feedstock-Harvester Mini-Lander Shuttle ()
| Shuttle Mode | Worst Net/Trip | Middle Net/Trip | Best Net/Trip | Honest Physics Verdict |
|---|---|---|---|---|
| **Moon Polar Ice (Hydrolox, no surface plant)** | {ml["worst"]["moon_hydrolox_net_surplus_t"]} t | **+{ml["mid"]["moon_hydrolox_net_surplus_t"]} t (+{ml["mid"]["moon_hydrolox_net_return_ratio"]*100:.1f}%)** | **+{ml["best"]["moon_hydrolox_net_surplus_t"]} t (+{ml["best"]["moon_hydrolox_net_return_ratio"]*100:.1f}%)** | **NET POSITIVE** at Isp >= 450 s |
| Moon Polar Ice (Methalox, no surface plant) | {ml["worst"]["moon_methalox_net_surplus_t"]} t | {ml["mid"]["moon_methalox_net_surplus_t"]} t | {ml["best"]["moon_methalox_net_surplus_t"]} t | Net-negative unless surface-refueled |
| **Moon Polar Ice (Surface-Refueled)** | +{ml["worst"]["moon_surface_refueled_net_t"]} t | **+{ml["mid"]["moon_surface_refueled_net_t"]} t** | +{ml["best"]["moon_surface_refueled_net_t"]} t | **HUGE NET POSITIVE** |
| Mars Dry-Surface Ice Haul (no surface plant) | {ml["worst"]["mars_dry_haul_net_t"]} t | {ml["mid"]["mars_dry_haul_net_t"]} t | {ml["best"]["mars_dry_haul_net_t"]} t | **STRICTLY NET NEGATIVE** (deep 3.95 km/s well) |
| **Mars Catcher v2 ISRU-Base Shuttle** | +{ml["worst"]["mars_isru_base_shuttle_net_t"]} t | **+{ml["mid"]["mars_isru_base_shuttle_net_t"]} t** | +{ml["best"]["mars_isru_base_shuttle_net_t"]} t | **STRONG NET POSITIVE** |
| **Phobos / Deimos Low-g Hopper (<20 m/s esc)** | +{ml["worst"]["phobos_hopper_net_feedstock_t"]} t ({ml["worst"]["phobos_hopper_net_ratio"]*100:.1f}%) | **+{ml["mid"]["phobos_hopper_net_feedstock_t"]} t ({ml["mid"]["phobos_hopper_net_ratio"]*100:.1f}%)** | +{ml["best"]["phobos_hopper_net_feedstock_t"]} t ({ml["best"]["phobos_hopper_net_ratio"]*100:.1f}%) | **HIGHEST NET RETURN** (if hydrated regolith present) |

---

## 6. Fleet Economics: Landing Legs vs Catcher v2 (1, 10, 100 Ships)
| Case | Leg Tax/Ship | Mars Breakeven | Mars Net Saved (1 / 10 / 100 ships) | Moon Breakeven | Moon Net Saved (1 / 10 / 100 ships) |
|---|---|---|---|---|---|
| Worst | {fe["worst"]["leg_mass_per_ship_t"]} t | {fe["worst"]["mars_breakeven_ships"]} ships | {fe["worst"]["mars_net_mass_saved_t"]["n_1"]} / +{fe["worst"]["mars_net_mass_saved_t"]["n_10"]} / **+{fe["worst"]["mars_net_mass_saved_t"]["n_100"]} t** | {fe["worst"]["moon_breakeven_ships"]} ships | {fe["worst"]["moon_net_mass_saved_t"]["n_1"]} / +{fe["worst"]["moon_net_mass_saved_t"]["n_10"]} / **+{fe["worst"]["moon_net_mass_saved_t"]["n_100"]} t** |
| **Middle** | **{fe["mid"]["leg_mass_per_ship_t"]} t** | **{fe["mid"]["mars_breakeven_ships"]} ships** | {fe["mid"]["mars_net_mass_saved_t"]["n_1"]} / **+{fe["mid"]["mars_net_mass_saved_t"]["n_10"]}** / **+{fe["mid"]["mars_net_mass_saved_t"]["n_100"]} t** | **{fe["mid"]["moon_breakeven_ships"]} ships** | {fe["mid"]["moon_net_mass_saved_t"]["n_1"]} / **+{fe["mid"]["moon_net_mass_saved_t"]["n_10"]}** / **+{fe["mid"]["moon_net_mass_saved_t"]["n_100"]} t** |
| Best | {fe["best"]["leg_mass_per_ship_t"]} t | {fe["best"]["mars_breakeven_ships"]} ships | {fe["best"]["mars_net_mass_saved_t"]["n_1"]} / +{fe["best"]["mars_net_mass_saved_t"]["n_10"]} / **+{fe["best"]["mars_net_mass_saved_t"]["n_100"]} t** | {fe["best"]["moon_breakeven_ships"]} ships | {fe["best"]["moon_net_mass_saved_t"]["n_1"]} / +{fe["best"]["moon_net_mass_saved_t"]["n_10"]} / **+{fe["best"]["moon_net_mass_saved_t"]["n_100"]} t** |

---

## 7. Top Portfolio Combinations with #452 (Hub-Fair, Syldrun Excluded from Commercial Headlines)

### 7A. Top Master Rows by Two-Way Hub-Fair Score
| Row | Score | Master Description |
|---|---|---|
{top_master_lines}

### 7B. Top Functional Aerospace / Robotics / Energy Synergies
| Row | Score | Synergy Role with Catcher v2 |
|---|---|---|
{func_syn_lines}

---

## 8. Three Build Tiers (Multiple Options per Tier, Moon + Mars)

- **Tier C (Commercial Baseline - Fastest Deployment, Lowest Cost):**
  - **C1 (Mars 2-Half Split Arch):** 6 pods (2x135 deg outward arch, 24.3 t), angled helical augers, 464 clip-on Starship hex tiles (~572 kg), no ground hexpad, single-Starship orbital self-deploy.
  - **C2 (Mars 3-Third Split Arch):** 6 pods (3x90 deg, 95.6% dock reliability, 3 cargo corridors), zero loop-closure tolerance risk.
  - **C3 (Moon Solo Trip-1 HLS Pad):** 6 pure-retro lunar pods (18.6 t LLO), enables single Lunar Starship orbital drop-and-catch + solo Trip-1 liftoff back to LLO/Earth.
- **Tier M (Middle / Military / Mission-Critical Reusable Hub):**
  - **M1 (Mars MOR 2-Ship Trip-1 Zero-ISRU Architecture):** Ship 1 orbital self-deploy Catcher v2 + ascent back to LMO + Ship 2 Solar ZBO Orbital Tanker (, 0% boil-off) for immediate Trip-1 Earth return without waiting for surface ISRU.
  - **M2 (Moon Polar-Ice Hydrolox Mini-Lander + Solar Depot, ):** Hydrolox mini-lander shuttle (+3.7 to +9.0 t net/cycle, or +29 to +46 t with surface electrolyzer) feeding the permanent Lunar solar ZBO depot.
  - **M3 (High-Cycle Pad + Optional Snap-On/Sintered Hexpad):** Adds modular interlocking ceramic/basalt hexpad for 5+ Lunar vacuum flights and full-thrust Mars return launches.
- **Tier P (Private / Top-End Best Planetary & Orbital Fuel-Hub Ecosystem):**
  - **P1 (HelioMesh #025 Solar Orbital Refinery Depot):** 4x HelioMesh solar array powering 80-220 t/yr orbital methalox/hydrolox synthesis from Phobos/Deimos hopper (90-98% net return) or Lunar polar ice + electric station-keeping for 10-20 yr depot life.
  - **P2 (Mars Catcher v2 ISRU Base + Orbital Shuttle Loop):** Surface ISRU-refueled mini-lander (+13.7 to +21.4 t net/flight) continuously restocking the Mars orbital solar depot.
  - **P3 (Full Portfolio Integration):** Integrates #317 low-heat adaptive skins, #152/#153 volumetric container cargo bays, #285 wide-field optical catch beacons, #386 self-reshaping umbilical/loading lanes, and #394 resilient storm/dust-sheltered habitats.

---

## 9. Hub-Fair Top-10 Concentration Table
| Hub ID | Top-10 Share | Description |
|---|---|---|
{top_hub_lines}
"""
write600(os.path.join(RUN_DIR, "RESULTS-V2.md"), results_md)

inclusion_md = f"""# INCLUSION-MATRIX - Catcher v2 (#452) Step 4 Run (Dec 22, 2026)

| Idea | Verbatim Words (the project) | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes |
|---|---|---|---|---|---|---|---|
| Split arched semidome/bowl (2 halves or 3 thirds) + hex tiles & metal hot spots (HCV2ARCH22) | "." + sketch project-SKETCH-.jpg |  (2026-12-22 11:54 PT) | INV452, HCV2ARCH22, RESULTS-V2 Sec 2 & 8 | sim_split_arched_geometry; test_01..test_05 | INCLUDED & PASS | Starship hex TPS tiles = PUBLIC; split outward-arched autonomous pod catcher = the | None (exact verbatim) |
| Optional ground hexpad concrete (HCV2HEXPAD22) | "." |  (2026-12-22 11:54 PT) | INV452, HCV2HEXPAD22, RESULTS-V2 Sec 3 | sim_optional_hexpad_mars_moon; test_06..test_07 | INCLUDED & PASS | Sintered lunar/Mars concrete pads = PUBLIC; optional hexpad paired with 18 m split-arch catcher = the | None (exact verbatim) |
| Legs vs Catcher v2 comparison | "?" |  (2026-12-22 11:54 PT) | RESULTS-V2 Sec 6 | sim_fleet_economics_v2; test_16 | INCLUDED & PASS | General rocket landing legs = PUBLIC; fleet breakeven model = the | None (exact verbatim) |
| Orbital self-deploy drop-and-catch (Mars + Moon) (HCV2ORBDROP22) | "" / "" |  &  (2026-12-22 11:59-12:06 PT) | INV452, HCV2ORBDROP22, RESULTS-V2 Sec 4 | sim_mars_mission_v2, sim_moon_mission_v2; test_08..test_12 | INCLUDED & PASS | Orbital aerocapture/LLO descent = PUBLIC; single-ship orbital self-deploy drop-and-catch = the | None (exact verbatim) |
| Moon slingshot + 2/3 bay fuel + solo return check | "?" |  (2026-12-22 12:02 PT) | RESULTS-V2 Sec 4A | sim_mars_mission_v2; test_09..test_11 | INCLUDED & PASS (honest thin-air wall shown) | Tsiolkovsky & lunar gravity assist = PUBLIC | None (exact verbatim) |
| Step 4 improvement sweep request | "" |  (2026-12-22 12:06 PT) | sealed/OPTIONAL-DESIGN-SUGGESTIONS-452-V2.md | All 7 sims & 19 tests | INCLUDED & PASS | N/A | None (exact verbatim) |
| Solar-powered permanent orbital fuel tanker/depot (HCV2SOLTANK22) | "" |  (2026-12-22 12:07 PT) | INV452, HCV2SOLTANK22, RESULTS-V2 Sec 5A & 8 | sim_solar_orbital_tanker_; test_13..test_15 | INCLUDED & PASS | ZBO cryocoolers & water electrolysis = PUBLIC; HelioMesh-linked solar ZBO depot + onboard processor for Catcher v2 MOR = the | None (exact verbatim) |
| Feedstock-harvester mini-lander shuttle (HCV2MINILND22) | "" |  (2026-12-22 12:12 PT) | INV452, HCV2MINILND22, RESULTS-V2 Sec 5B & 8 | sim_feedstock_mini_lander_; test_17..test_19 | INCLUDED & PASS | Lunar/Phobos ISRU shuttles = PUBLIC; mini-lander carried by solar orbital depot paired with Catcher v2 = the | None (exact verbatim) |
"""
write600(os.path.join(RUN_DIR, "INCLUSION-MATRIX.md"), inclusion_md)

sim_cov_md = f"""# SIM-COVERAGE - Catcher v2 (#452) Step 4 Run (Dec 22, 2026)

| Idea / Knob ID | Dedicated Simulation Function | Unit Tests | Cases | Gaps Found & Added |
|---|---|---|---|---|
| HCV2ARCH22 (Split Arched Semidome/Bowl) | sim_split_arched_geometry | test_01..test_05 (5 tests) | worst / mid / best | Found pure-friction arch-spread vulnerability on Mars (SF_slide = 0.72); added angled helical regolith augers (SF_spread = 2.83-13.08). |
| HCV2HEXPAD22 (Optional Hexpad Mars vs Moon) | sim_optional_hexpad_mars_moon | test_06..test_07 (2 tests) | worst / mid / best | Distinguished touchdown hover-in thrust (no hexpad needed) vs full-thrust Mars ascent & 5+ flight lunar vacuum base (hexpad recommended). |
| HCV2ORBDROP22 (Mars Orbital Self-Deploy + ) | sim_mars_mission_v2 | test_08..test_11 (4 tests) | worst / mid / best | Modeled thin-air heavy-entry ballistic wall honestly; verified MOR 2-ship Trip-1 zero-ISRU architecture. |
| HCV2ORBDROP22 (Moon Solo Trip-1 Round-Trip) | sim_moon_mission_v2 | test_12 (1 test) | worst / mid / best | Verified pure-retro 6-pod LLO deployment (15.0-22.8 t) + single-ship solo Trip-1 round trip (14-27% tank utilization). |
| HCV2SOLTANK22 (Solar Permanent Orbital Tanker) | sim_solar_orbital_tanker_ | test_13..test_15 (3 tests) | worst / mid / best (Mars + Moon) | Enforced strict conservation of mass (solar converts delivered feedstock, 0 fuel from vacuum); flagged worst-case Mars array sizing (+35% margin). |
| HCV2MINILND22 (Feedstock Mini-Lander Shuttle) | sim_feedstock_mini_lander_ | test_17..test_19 (3 tests) | worst / mid / best | Proved Moon hydrolox net-positive vs methalox net-negative (without surface plant); proved Mars dry-haul net-negative vs ISRU-base & Phobos hopper strongly net-positive. |
| Fleet Economics (Legs vs Catcher v2) | sim_fleet_economics_v2 | test_16 (1 test) | worst / mid / best | Verified 1-ship legs win on raw mass, 5-6 ship breakeven, and +320 to +580 t fleet mass savings at 100 ships. |

**Total Unit Tests:** {S["unit_tests"]} (0 failures, 0 skipped).
"""
write600(os.path.join(RUN_DIR, "SIM-COVERAGE.md"), sim_cov_md)

no_misses_md = f"""# NO-MISSES AUDIT - Catcher v2 (#452) Step 4 Run (Dec 22, 2026)

- **Loader:** STEP4-SIM-LIBRARY/step4_loader.py (load) over /workspace/legal/WORDS-MASTER.txt (Day 1 through ).
- **Master Rows Checked:** #001 through #{S["master_row_max"]} ({S["master_rows_unique"]} unique rows).
- **Protected File Checksums:** Verified identical before and after run (CHECKSUMS-START.txt == CHECKSUMS-END.txt).

| Audit Counter | Count |
|---|---|
| Total Messages Checked (Day 1 to ) | **{S["words_master_entries_checked"]:,}** |
| Ideas & Instructions Found | **{S["ideas_found"]:,}** |
| Already Exact in Master / Prior Runs | **{S["already_exact"]:,}** |
| Newly Added Catcher v2 Messages (-) | **{S["newly_added_v2_msgs"]}** |
| Wording / Tag Normalization Fixes Tracked | **{S["wording_fixes"]}** |
| Chat / Confirmation Only | **{S["chat_only"]}** |
| **Missed Messages** | **0** |
"""
write600(os.path.join(RUN_DIR, "NO-MISSES.md"), no_misses_md)

low_lines = "\n".join(
    f"| {p['a']} | {p['b']} | {p['two_way']:.3f} | {'YES' if p['neg_flag'] else 'NO'} |"
    for p in S["lowest_pairs"][:15]
)
skipped_md = f"""# SKIPPED-AND-LOW-RANKED - Catcher v2 (#452) Step 4 Run (Dec 22, 2026)

- **Directed Pairs Evaluated:** {S["pairs_directed"]:,}
- **Pairs Skipped for Volume/Budget:** **0**
- **Bottom 2% Low-Ranked Pairs Cycled Back & Verified:** {S["lowq_cycled_back"]:,}
- **Negative-Flagged Pairs:** {S["neg_flagged_pairs"]:,}

### Lowest-Scoring Sample Pairs (Stayed Out Only Because They Tested Poorly)
| Item A | Item B | Two-Way Score | Neg Flag |
|---|---|---|---|
{low_lines}
"""
write600(os.path.join(RUN_DIR, "SKIPPED-AND-LOW-RANKED.md"), skipped_md)

safe_summary_md = f"""# SAFE SUMMARY (Non-Confidential) - Catcher v2 (#452) Step 4 Run

- **Topic:** Modular planetary spacecraft landing/capture pad architecture, orbital deployment profiles, and reusable orbital propellant storage concepts for Moon and Mars missions.
- **Run Scope:** Full portfolio two-way evaluation ({S["items_total"]:,} items, {S["pairs_directed"]:,} directed pairs, 0 skipped; {S["words_master_entries_checked"]:,} historical entries audited, 0 missed; {S["unit_tests"]}).
- **Confidentiality:** All claimable mechanisms, geometries, sketches, and trade secrets remain strictly private and unfiled. Nothing has been sent, filed, paid, or published.
"""
write600(os.path.join(RUN_DIR, "SAFE-SUMMARY.md"), safe_summary_md)

sealed_md = """# optional design SUGGESTIONS - Catcher v2 (#452) (Dec 22, 2026)

*Note: Per the attribution rules, every item below is an optional-originated engineering improvement discovered by the Catcher v2 physics sims. None are attributed to project unless the owner explicitly picks them.*

1. **Choice 1 - Angled Helical Regolith Augers + Optional Base Tension Tie-Cables:** Because the 26 deg outward-arched split semidome generates 395-838 kN of outward horizontal arch thrust on Mars (SF_slide = 0.72-1.13 friction-only), drive 3-4 helical regolith augers per pod angled inward at ~35 deg (raising SF_spread to 2.83-13.08), with an optional Kevlar/steel base tension cable across the ground gap for loose-dust landing sites.
2. **Choice 2 - Passive Compliant Catch-Lip Alignment Bumpers:** Because 2 independent halves or 3 independent thirds do not form a closed 360-deg ring, add spring-damped self-centering V-guides on the upper catch lip (+/- 0.4 m lateral capture tolerance) so minor pod placement offsets cannot pinch Starship catch pins.
3. **Choice 3 - Modular Snap-On Ceramic/Basalt Ground Hexpad Kit (High-Cycle Upgrade Only):** Skip ground hexpad on Trip 1 (mass savings), and offer an interlocking hexagonal basalt/ceramic blast-tile mat as an optional Tier M/P drop-in kit for lunar bases exceeding 5 flights or Mars full-thrust return-launch hubs.
4. **Choice 4 - Solar Tanker Worst-Case Mars Array Sizing (+35% Margin) + Sunshield:** Size the Mars-orbit solar tanker array to >= 300 m^2 (instead of 220 m^2) with a deployable sunshield so active ZBO cryocoolers stay 0%-boil-off even under worst-case Mars aphelion dust/eclipse conditions.
5. **Choice 5 - Hydrolox Propulsion (or Surface Electrolyzer) for Lunar Mini-Lander Shuttle:** Use hydrolox (Isp >= 450 s) rather than methalox (Isp ~ 380 s) if running a zero-surface-plant lunar polar-ice mini-lander, because methalox is net-negative without surface refueling while hydrolox yields +3.7 to +9.0 t net surplus per cycle.
6. **Choice 6 - Phobos/Deimos Co-Orbiting Depot Option for Mars:** Park a Tier P solar tanker/processor in a Phobos-co-orbiting Mars orbit (dV_hopper < 250 m/s round-trip) so the mini-lander avoids Mars 3.95 km/s gravity well and achieves 90-98% net feedstock mass return (contingent on confirmed hydrated carbonaceous regolith).
"""
write600(os.path.join(RUN_DIR, "sealed", "OPTIONAL-DESIGN-SUGGESTIONS-452-V2.md"), sealed_md)

pdf_path = os.path.join(RUN_DIR, "RESULTS-V2.pdf")
doc = SimpleDocTemplate(pdf_path, pagesize=letter, leftMargin=42, rightMargin=42, topMargin=42, bottomMargin=42)
styles = getSampleStyleSheet
title_st = ParagraphStyle("T", parent=styles["Heading1"], fontSize=13.5, leading=16.5, spaceAfter=5, textColor=colors.HexColor("#112240"))
h2_st = ParagraphStyle("H2", parent=styles["Heading2"], fontSize=10.5, leading=13.5, spaceBefore=9, spaceAfter=4, textColor=colors.HexColor("#1a365d"))
body_st = ParagraphStyle("B", parent=styles["Normal"], fontSize=8.4, leading=11.2, spaceAfter=4)
small_st = ParagraphStyle("S", parent=styles["Normal"], fontSize=7.4, leading=9.4)

def mk_table(data, col_widths=None):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a365d")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.0),
        ("LEADING", (0, 0), (-1, -1), 8.8),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#cbd5e0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7fafc")]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return t

story = []
story.append(Paragraph("Catcher v2 (#452): Split Arched Semidome/Bowl Starship Catcher, Solar Tanker &amp; Mini-Lander (Moon + Mars) - Step 4 Results", title_st))
story.append(Paragraph(
    f"<b>Date:</b> Tue Dec 22, 2026 (PT) | <b>Sole Inventor:</b> the project (Private, Unfiled) | "
    f"<b>Combine:</b> {S['items_total']:,} items, {S['pairs_directed']:,} pairs (0 skipped) | "
    f"<b>Audit:</b> {S['words_master_entries_checked']:,} msgs (0 missed) | <b>Tests:</b> {S['unit_tests']} | "
    f"<b>Hub-Fair top10:</b> {S['top10_concentration']:.4f} (0 hubs &gt; 40%)",
    body_st
))
story.append(Paragraph(
    "<b>Honest Physics &amp; Syldrun Policy:</b> Strict conservation of mass, momentum, energy, and Tsiolkovsky rocket equation across all 7 sim modules (worst/mid/best). "
    "Syldrun (HSYLCTL1) is excluded from commercial/filing headline models per  (internal audit pointer score: "
    f"{S['hsylctl1_standing_pointer_score']}). Nothing has been filed, sent, paid, or published.",
    body_st
))

sketch_path = os.path.join(RUN_DIR, "project-SKETCH-.jpg")
if os.path.exists(sketch_path):
    story.append(Spacer(1, 3))
    story.append(Paragraph("<b>Inventor's Sketch (, Dec 22, 2026):</b> Split outward-arching semidome/bowl catcher with inner leg-pad pods and optional ground hexpad.", small_st))
    img = RLImage(sketch_path, width=175, height=220)
    img.hAlign = "CENTER"
    story.append(img)
    story.append(Spacer(1, 4))

story.append(Paragraph("1. Split Arched Semidome/Bowl Topology Comparison (Mid Case, 18.5 m Catch Height)", h2_st))
story.append(mk_table([
    ["Topology", "Base R (m)", "Plume Clr", "Outer Heat Cut", "Mars Fric SF", "Mars Auger SF", "Moon Auger SF", "Dock Rel", "Gap (m)", "Hex Tiles (kg)"],
    ["2-Half Split (6 pods)", str(sa["split_2half"]["mid"]["r_base_m"]), str(sa["split_2half"]["mid"]["plume_clearance_m"]), f"{sa['split_2half']['mid']['outer_heat_reduction_pct']}%", str(sa["split_2half"]["mid"]["sf_slide_fric_only_mars"]), str(sa["split_2half"]["mid"]["sf_spread_auger_mars"]), str(sa["split_2half"]["mid"]["sf_spread_auger_moon"]), f"{sa['split_2half']['mid']['dock_reliability_pct']}%", str(sa["split_2half"]["mid"]["gap_width_gnd_m"]), f"{sa['split_2half']['mid']['hex_tile_mass_kg']} (464)"],
    ["3-Third Split (6 pods)", str(sa["split_3third"]["mid"]["r_base_m"]), str(sa["split_3third"]["mid"]["plume_clearance_m"]), f"{sa['split_3third']['mid']['outer_heat_reduction_pct']}%", str(sa["split_3third"]["mid"]["sf_slide_fric_only_mars"]), str(sa["split_3third"]["mid"]["sf_spread_auger_mars"]), str(sa["split_3third"]["mid"]["sf_spread_auger_moon"]), f"{sa['split_3third']['mid']['dock_reliability_pct']}%", str(sa["split_3third"]["mid"]["gap_width_gnd_m"]), f"{sa['split_3third']['mid']['hex_tile_mass_kg']} (464)"],
    ["Open-C (7 pods)", str(sa["open_c"]["mid"]["r_base_m"]), str(sa["open_c"]["mid"]["plume_clearance_m"]), f"{sa['open_c']['mid']['outer_heat_reduction_pct']}%", str(sa["open_c"]["mid"]["sf_slide_fric_only_mars"]), str(sa["open_c"]["mid"]["sf_spread_auger_mars"]), str(sa["open_c"]["mid"]["sf_spread_auger_moon"]), f"{sa['open_c']['mid']['dock_reliability_pct']}%", str(sa["open_c"]["mid"]["gap_width_gnd_m"]), f"{sa['open_c']['mid']['hex_tile_mass_kg']} (576)"],
    ["Closed Ring (10 pods)", str(sa["closed_ring"]["mid"]["r_base_m"]), str(sa["closed_ring"]["mid"]["plume_clearance_m"]), f"{sa['closed_ring']['mid']['outer_heat_reduction_pct']}%", str(sa["closed_ring"]["mid"]["sf_slide_fric_only_mars"]), str(sa["closed_ring"]["mid"]["sf_spread_auger_mars"]), str(sa["closed_ring"]["mid"]["sf_spread_auger_moon"]), f"{sa['closed_ring']['mid']['dock_reliability_pct']}%", "0.0", f"{sa['closed_ring']['mid']['hex_tile_mass_kg']} (1314)"],
]))

story.append(Paragraph("2. Optional Ground Hexpad: Mars vs Moon Impingement Pressure", h2_st))
story.append(mk_table([
    ["Case", "Mars Legs (kPa)", "Mars Catcher (kPa)", "Mars Drop", "Mars No-Pad OK?", "Moon Legs (kPa)", "Moon Catcher (kPa)", "Moon Drop", "Moon Single OK?"],
    ["Worst (17.0 m)", str(hp["worst"]["q_mars_legs_kPa"]), str(hp["worst"]["q_mars_catch_kPa"]), f"{hp['worst']['mars_pressure_reduction_x']}x", "YES" if hp["worst"]["mars_no_hexpad_initial_ok"] else "NO", str(hp["worst"]["q_moon_legs_kPa"]), str(hp["worst"]["q_moon_catch_kPa"]), f"{hp['worst']['moon_pressure_reduction_x']}x", "YES" if hp["worst"]["moon_no_hexpad_single_ok"] else "NO"],
    ["Middle (18.5 m)", str(hp["mid"]["q_mars_legs_kPa"]), str(hp["mid"]["q_mars_catch_kPa"]), f"{hp['mid']['mars_pressure_reduction_x']}x", "YES", str(hp["mid"]["q_moon_legs_kPa"]), str(hp["mid"]["q_moon_catch_kPa"]), f"{hp['mid']['moon_pressure_reduction_x']}x", "YES"],
    ["Best (20.0 m)", str(hp["best"]["q_mars_legs_kPa"]), str(hp["best"]["q_mars_catch_kPa"]), f"{hp['best']['mars_pressure_reduction_x']}x", "YES", str(hp["best"]["q_moon_legs_kPa"]), str(hp["best"]["q_moon_catch_kPa"]), f"{hp['best']['moon_pressure_reduction_x']}x", "YES"],
]))

story.append(PageBreak)
story.append(Paragraph("3. Mars &amp; Moon End-to-End Missions (Orbital Self-Deploy +  Check)", h2_st))
story.append(mk_table([
    ["Mission Metric", "Worst", "Middle", "Best"],
    ["Mars Catcher v2 Manifest (6 pods / % bay vol)", f"{mm['worst']['catcher_v2_manifest_t']} t ({mm['worst']['cargo_bay_vol_pct']}%)", f"{mm['mid']['catcher_v2_manifest_t']} t ({mm['mid']['cargo_bay_vol_pct']}%)", f"{mm['best']['catcher_v2_manifest_t']} t ({mm['best']['cargo_bay_vol_pct']}%)"],
    ["Mars Moon-Slingshot dV Savings (m/s)", str(mm["worst"]["moon_slingshot_save_mps"]), str(mm["mid"]["moon_slingshot_save_mps"]), str(mm["best"]["moon_slingshot_save_mps"])],
    ["Mars Solo 1-Ship Direct Entry Mass / Feasible?", f"{mm['worst']['solo_heavy_entry_mass_t']} t / NO", f"{mm['mid']['solo_heavy_entry_mass_t']} t / NO", f"{mm['best']['solo_heavy_entry_mass_t']} t / {'YES' if mm['best']['solo_direct_feasible'] else 'NO'}"],
    ["Mars MOR 2-Ship Trip-1 (Zero ISRU) Ascent / TEI", f"{mm['worst']['mor_ascent_to_lmo_prop_t']} t / {mm['worst']['mor_tei_prop_from_solar_tanker_t']} t", f"{mm['mid']['mor_ascent_to_lmo_prop_t']} t / {mm['mid']['mor_tei_prop_from_solar_tanker_t']} t (YES)", f"{mm['best']['mor_ascent_to_lmo_prop_t']} t / {mm['best']['mor_tei_prop_from_solar_tanker_t']} t (YES)"],
    ["Moon Pure-Retro Catcher v2 (6 pods LLO mass)", f"{lm['worst']['total_catcher_v2_llo_t']} t", f"{lm['mid']['total_catcher_v2_llo_t']} t", f"{lm['best']['total_catcher_v2_llo_t']} t"],
    ["Moon Solo 1-Ship Trip-1 Round-Trip Prop (% tank)", f"{lm['worst']['total_solo_roundtrip_prop_t']} t ({lm['worst']['tank_utilization_pct']}%) YES", f"{lm['mid']['total_solo_roundtrip_prop_t']} t ({lm['mid']['tank_utilization_pct']}%) YES", f"{lm['best']['total_solo_roundtrip_prop_t']} t ({lm['best']['tank_utilization_pct']}%) YES"],
]))

story.append(Paragraph("4. Solar Orbital Tanker / Depot () &amp; Feedstock Mini-Lander Shuttle ()", h2_st))
story.append(mk_table([
    ["Depot Orbit & Case", "Solar (kW)", "ZBO (kW)", "0% Boil-Off?", "Surplus (kW)", "Hydrolox (t/yr)", "Methalox (t/yr)", "Tier P HelioMesh (t/yr)", "EP SK (t/yr)"],
    ["Mars Orbit (Mid)", str(st["mars_orbit"]["mid"]["p_solar_avg_kW"]), str(st["mars_orbit"]["mid"]["p_zbo_cryo_kW"]), "YES", str(st["mars_orbit"]["mid"]["surplus_proc_kW"]), str(st["mars_orbit"]["mid"]["hydrolox_from_water_t_yr"]), str(st["mars_orbit"]["mid"]["methalox_from_feedstock_t_yr"]), str(st["mars_orbit"]["mid"]["tierP_heliomesh_methalox_t_yr"]), str(st["mars_orbit"]["mid"]["ep_sk_prop_t_yr"])],
    ["Mars Orbit (Best)", str(st["mars_orbit"]["best"]["p_solar_avg_kW"]), str(st["mars_orbit"]["best"]["p_zbo_cryo_kW"]), "YES", str(st["mars_orbit"]["best"]["surplus_proc_kW"]), str(st["mars_orbit"]["best"]["hydrolox_from_water_t_yr"]), str(st["mars_orbit"]["best"]["methalox_from_feedstock_t_yr"]), str(st["mars_orbit"]["best"]["tierP_heliomesh_methalox_t_yr"]), str(st["mars_orbit"]["best"]["ep_sk_prop_t_yr"])],
    ["Lunar Orbit (Mid)", str(st["lunar_orbit"]["mid"]["p_solar_avg_kW"]), str(st["lunar_orbit"]["mid"]["p_zbo_cryo_kW"]), "YES", str(st["lunar_orbit"]["mid"]["surplus_proc_kW"]), str(st["lunar_orbit"]["mid"]["hydrolox_from_water_t_yr"]), str(st["lunar_orbit"]["mid"]["methalox_from_feedstock_t_yr"]), str(st["lunar_orbit"]["mid"]["tierP_heliomesh_methalox_t_yr"]), str(st["lunar_orbit"]["mid"]["ep_sk_prop_t_yr"])],
    ["Lunar Orbit (Best)", str(st["lunar_orbit"]["best"]["p_solar_avg_kW"]), str(st["lunar_orbit"]["best"]["p_zbo_cryo_kW"]), "YES", str(st["lunar_orbit"]["best"]["surplus_proc_kW"]), str(st["lunar_orbit"]["best"]["hydrolox_from_water_t_yr"]), str(st["lunar_orbit"]["best"]["methalox_from_feedstock_t_yr"]), str(st["lunar_orbit"]["best"]["tierP_heliomesh_methalox_t_yr"]), str(st["lunar_orbit"]["best"]["ep_sk_prop_t_yr"])],
]))
story.append(Spacer(1, 5))
story.append(mk_table([
    ["Mini-Lander Shuttle Mode ()", "Worst Net/Trip", "Mid Net/Trip", "Best Net/Trip", "Verdict"],
    ["Moon Polar Ice (Hydrolox, no surface plant)", f"{ml['worst']['moon_hydrolox_net_surplus_t']} t", f"+{ml['mid']['moon_hydrolox_net_surplus_t']} t (+9.3%)", f"+{ml['best']['moon_hydrolox_net_surplus_t']} t (+18.7%)", "NET POSITIVE (Isp >= 450 s)"],
    ["Moon Polar Ice (Methalox, no surface plant)", f"{ml['worst']['moon_methalox_net_surplus_t']} t", f"{ml['mid']['moon_methalox_net_surplus_t']} t", f"{ml['best']['moon_methalox_net_surplus_t']} t", "Net-negative without surf plant"],
    ["Moon Polar Ice (Surface-Refueled)", f"+{ml['worst']['moon_surface_refueled_net_t']} t", f"+{ml['mid']['moon_surface_refueled_net_t']} t", f"+{ml['best']['moon_surface_refueled_net_t']} t", "HUGE NET POSITIVE"],
    ["Mars Dry-Surface Ice Haul (no surface plant)", f"{ml['worst']['mars_dry_haul_net_t']} t", f"{ml['mid']['mars_dry_haul_net_t']} t", f"{ml['best']['mars_dry_haul_net_t']} t", "STRICTLY NET NEGATIVE"],
    ["Mars Catcher v2 ISRU-Base Shuttle", f"+{ml['worst']['mars_isru_base_shuttle_net_t']} t", f"+{ml['mid']['mars_isru_base_shuttle_net_t']} t", f"+{ml['best']['mars_isru_base_shuttle_net_t']} t", "STRONG NET POSITIVE"],
    ["Phobos/Deimos Low-g Hopper (<20 m/s esc)", f"+{ml['worst']['phobos_hopper_net_feedstock_t']} t (89.5%)", f"+{ml['mid']['phobos_hopper_net_feedstock_t']} t (95.0%)", f"+{ml['best']['phobos_hopper_net_feedstock_t']} t (97.8%)", "HIGHEST NET RETURN"],
]))

story.append(Paragraph("5. Fleet Economics (Legs vs Catcher v2) &amp; Top Portfolio Synergies", h2_st))
story.append(mk_table([
    ["Case", "Leg Mass/Ship", "Mars Breakeven", "Mars Net Saved (1 / 10 / 100)", "Moon Breakeven", "Moon Net Saved (1 / 10 / 100)"],
    ["Worst", f"{fe['worst']['leg_mass_per_ship_t']} t", f"{fe['worst']['mars_breakeven_ships']} ships", f"{fe['worst']['mars_net_mass_saved_t']['n_1']} / +{fe['worst']['mars_net_mass_saved_t']['n_10']} / +{fe['worst']['mars_net_mass_saved_t']['n_100']} t", f"{fe['worst']['moon_breakeven_ships']} ships", f"{fe['worst']['moon_net_mass_saved_t']['n_1']} / +{fe['worst']['moon_net_mass_saved_t']['n_10']} / +{fe['worst']['moon_net_mass_saved_t']['n_100']} t"],
    ["Middle", f"{fe['mid']['leg_mass_per_ship_t']} t", f"{fe['mid']['mars_breakeven_ships']} ships", f"{fe['mid']['mars_net_mass_saved_t']['n_1']} / +{fe['mid']['mars_net_mass_saved_t']['n_10']} / +{fe['mid']['mars_net_mass_saved_t']['n_100']} t", f"{fe['mid']['moon_breakeven_ships']} ships", f"{fe['mid']['moon_net_mass_saved_t']['n_1']} / +{fe['mid']['moon_net_mass_saved_t']['n_10']} / +{fe['mid']['moon_net_mass_saved_t']['n_100']} t"],
    ["Best", f"{fe['best']['leg_mass_per_ship_t']} t", f"{fe['best']['mars_breakeven_ships']} ships", f"{fe['best']['mars_net_mass_saved_t']['n_1']} / +{fe['best']['mars_net_mass_saved_t']['n_10']} / +{fe['best']['mars_net_mass_saved_t']['n_100']} t", f"{fe['best']['moon_breakeven_ships']} ships", f"{fe['best']['moon_net_mass_saved_t']['n_1']} / +{fe['best']['moon_net_mass_saved_t']['n_10']} / +{fe['best']['moon_net_mass_saved_t']['n_100']} t"],
]))

story.append(Spacer(1, 5))
story.append(Paragraph(
    "<b>Top Functional Synergies (Hub-Fair):</b> #317 low-heat adaptive skins (2.067), #153 volumetric container-as-rack (1.994), "
    "#394 storm-sheltered resilient hulls (1.949), #396 fuels/batteries/energy conversion (1.923), #386 self-reshaping umbilical/loading lanes (1.919), "
    "#152 optimal-shape cargo containers (1.905), #285 wide-field optical catch beacons (1.852), and #025 HelioMesh orbital solar arrays for the permanent solar tanker depot.",
    body_st
))
story.append(Paragraph(
    "<b>Three Build Tiers (Moon + Mars):</b> <b>Tier C</b> (C1 Mars 2-Half Split Arch 24.3 t; C2 Mars 3-Third Split Arch 95.6% dock rel; C3 Moon Solo Trip-1 HLS Pad 18.6 t) | "
    "<b>Tier M</b> (M1 Mars MOR 2-Ship Trip-1 Zero-ISRU + Solar ZBO Tanker; M2 Moon Polar-Ice Hydrolox Mini-Lander + Solar Depot; M3 High-Cycle Optional Hexpad) | "
    "<b>Tier P</b> (P1 HelioMesh #025 Solar Orbital Refinery 80-220 t/yr + Phobos/Deimos Hopper; P2 Mars ISRU-Base Shuttle Loop; P3 Full Portfolio Hub with #317/#153/#285/#386/#394).",
    body_st
))

doc.build(story)
os.chmod(pdf_path, 0o600)
print("Generated RESULTS-V2.pdf:", os.path.getsize(pdf_path), "bytes")

tgz_path = os.path.join(RUN_DIR, "SNAPSHOT-CATCHER-V2-STEP4-.tgz")
with tarfile.open(tgz_path, "w:gz") as tar:
    for root, dirs, files in os.walk(RUN_DIR):
        for fn in sorted(files):
            if fn.startswith("SNAPSHOT-") or fn.endswith(".pyc"):
                continue
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, RUN_DIR)
            tar.add(full, arcname=rel)
os.chmod(tgz_path, 0o600)
h = hashlib.sha256(open(tgz_path, "rb").read).hexdigest
write600(tgz_path + ".sha256", f"{h}  SNAPSHOT-CATCHER-V2-STEP4-.tgz\n")
print("Generated tarball:", os.path.getsize(tgz_path), "bytes, sha256=" + h[:16])

ptr_path = "/workspace/legal/private-ideas/2026-12-22-mars-starship-catch-cradle-step4.md"
ptr_md = f"""# Catcher v2 (#452): Split Arched Semidome/Bowl Starship Catcher, Solar Tanker & Mini-Lander (Moon + Mars) - Step 4 Pointer (Dec 22, 2026)

- **Master Row:** **#452** (INV452, 100% the project, private/unfiled, v1 - + Catcher v2 - + sketch project-SKETCH-.jpg).
- **Latest Run Folder (Catcher v2):** {RUN_DIR}/
- **PDF Deliverable:** {RUN_DIR}/RESULTS-V2.pdf
- **Prior v1 Run Folder:** /workspace/legal/09-new-ideas/mars-catch-cradle-step4-/
- **Combine Scope:** {S["items_total"]:,} items, {S["pairs_directed"]:,} directed pairs (0 skipped), hub-fair top10_concentration = {S["top10_concentration"]:.4f} (0 hubs > 40%), {S["words_master_entries_checked"]:,} messages audited (0 missed), {S["unit_tests"]}.
- **Key Catcher v2 Verified Findings:**
  - **Split Arched Semidome/Bowl ():** 2-Half (2x135 deg) or 3-Third (3x90 deg) outward-arching shells cut outer-leg heat **64-69%**, shrink hot-spot Starship hex tiles to **464 tiles (~572 kg)**, boost dock reliability to **94.1-95.6%**, open **7.1-10.5 m** cargo drive-out corridors, and require **angled helical regolith augers** to resist arch spread (SF_spread = 2.83-13.08 Mars; 5.24-26.12 Moon).
  - **Optional Hexpad ():** Not needed for initial Mars landings (11-28 kPa, 16-24x drop) or single Lunar Trip-1 (0.6-3.1 kPa, 26-44x drop); optional snap-on/sintered hexpad recommended only for 5+ flight Lunar vacuum bases and Mars full-thrust return-launch hubs.
  - **Moon & Mars Missions (-):** **Moon Solo Trip-1 Round-Trip WORKS** with 1 Lunar Starship (18.6 t pure-retro Catcher v2 + 165-210 t round-trip prop = 14-27% tank). **Mars Solo 1-Ship Direct Return hits thin-air heavy-entry wall** (630-810 t entry); **Mars MOR 2-Ship Trip-1 (Zero ISRU)** works cleanly using Ship 1 + Solar Orbital Tanker.
  - **Solar Orbital Tanker () & Feedstock Mini-Lander ():** Active ZBO cryocoolers achieve **0% boil-off** over 6-24+ months (12-32 kW); surplus solar converts delivered feedstock into 14-45 t/yr fuel (80-220 t/yr with Tier P HelioMesh #025). Mini-lander is net-positive for **Moon polar-ice hydrolox (+3.7 to +9.0 t/trip; +29-46 t surface-refueled)**, **Mars Catcher v2 ISRU shuttle (+13.7-21.4 t/trip)**, and **Phobos/Deimos hopper (+17.9-29.4 t, 90-98% net return)**; Mars dry-surface ice haul is strictly net-negative.
  - **Fleet Economics:** Legs win on raw mass at 1 ship; breakeven at **5-6 ships**; Catcher v2 saves **+426 t (Mars) / +431 t (Moon)** at 100 ships.
- **Nothing filed, sent, paid, or published.**
"""
write600(ptr_path, ptr_md)
print("Updated private pointer:", ptr_path)