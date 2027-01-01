"""Item 2: Ground versions of the rocket engine (dossier 104) vs strongest real ground alternatives."""
import json

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-b"

results = []
def add(ver, msg_ids, outcome, key_res, baseline, be, limits, data=None):
    results.append({"version": ver, "message_ids": msg_ids, "outcome": outcome,
                    "key_result": key_res, "baseline": baseline, "break_even": be, "limits": limits, "data": data or {}})

fuel_cost_kwh_th = 0.0136  # 4 USD/MMBtu
lcoe_7ha = fuel_cost_kwh_th / 0.64 + 0.014 + 0.006
lcoe_rocket_air = fuel_cost_kwh_th / 0.44 + 0.012 + 0.045
lcoe_rocket_oxy = fuel_cost_kwh_th / 0.50 + 0.025 + 0.045
add("Ground power generator (rocket-derived turbine)", ";",
    "loses",
    f"Air-breathing rocket-derived turbine: 44% LHV eff, LCOE ~USD {lcoe_rocket_air:.3f}/kWh (oxy-fuel ~USD {lcoe_rocket_oxy:.3f}/kWh with O2 plant) vs GE 7HA.03 combined cycle at 64.0% LHV and ~USD {lcoe_7ha:.3f}/kWh",
    "GE Vernova 7HA.03 combined-cycle gas turbine (64.0% LHV, 25,000 hr overhaul, GE Fact Sheet)",
    "Needs >=60% LHV efficiency AND >=15,000 hr hot-section overhaul life to match CCGT; only competitive as ultra-compact emergency peaker (<50 hr/yr)",
    "First-order LCOE at USD 4/MMBtu natural gas, 80% capacity factor; CO2 capture value not credited",
    {"lcoe_7ha": round(lcoe_7ha, 4), "lcoe_rocket_air": round(lcoe_rocket_air, 4), "lcoe_rocket_oxy": round(lcoe_rocket_oxy, 4)})

e_sulzer = 8000 * 1000 / 0.86 * 0.08
e_tpump = 8000 * 1000 / 0.75 * 0.08
add("High-head industrial pump (rocket turbopump derivative)", ";",
    "loses",
    f"Continuous 1 MW duty: 75% eff costs USD {e_tpump/1000:.0f}k/yr in power + short bearing life (~500 hr) vs Sulzer/Flowserve multistage centrifugal at 86% eff (USD {e_sulzer/1000:.0f}k/yr, 40,000 hr life)",
    "Sulzer / Flowserve multistage industrial centrifugal pump (86% hydraulic eff, 40,000 hr life)",
    "Loses on continuous industrial duty; wins only where extreme power-to-weight matters (portable disaster dewatering or firefighting <50 hr/yr)",
    "Cavitation and NPSH margins favor slower industrial pumps on water",
    {"cost_sulzer_k": round(e_sulzer/1000, 1), "cost_tpump_k": round(e_tpump/1000, 1)})

add("High-flux industrial process heater and furnace burner", ";;",
    "loses",
    "Compressing gas/O2 to rocket pressure wastes ~12% parasitic power before expanding into an atmospheric furnace; thermal eff ~78% net vs 90% for industrial recuperated oxy-fuel burner at ~5x higher capex",
    "Industrial recuperated natural-gas / oxy-fuel burner (Linde / Air Liquide class, 88-92% thermal eff, ~USD 80/kWth)",
    "Atmospheric burners already reach adiabatic flame temp without high-pressure vessel cost; only wins for niche supersonic thermal-spray coating",
    "Does not credit unmeasured liner materials",
    {"eff_rocket_net": 0.78, "eff_industrial": 0.90})

add("Compact high-flux heat exchanger and chiller loop from engine channels", ";",
    "mixed",
    "Matches published printed-circuit heat exchangers (Heatric class) on extreme heat flux (>1 MW/m2), but loses on cost (~3-5x per m2) and pressure drop against standard brazed plate-fin exchangers and COP 5.5 chillers on ordinary industrial cooling",
    "Alfa Laval brazed plate-fin HX and industrial two-stage vapor-compression chiller (COP 5.5)",
    "Wins only where heat flux exceeds ~1 MW/m2 or footprint is severely constrained",
    "First-order cost and COP comparison",
    {"cop_baseline": 5.5})

add("Safe engine parts mixed into other ground inventions (steel furnace, oil refinery, Dataplex)", ";",
    "mixed",
    "Low-pressure nozzle/down-draft geometry and compact cooling channels transfer usefully to the steel furnace and refinery off-gas turbine (~47% eff, matching standard gas turbine in t07-review); high-pressure rocket combustors lose on cost and life against commercial turbines/boilers",
    "Commercial gas turbine (47% simple / 64% CCGT) and industrial furnace burners",
    "Keep low-pressure flow-shaping and cooling geometry; drop 350-bar rocket combustors for continuous ground duty",
    "Consistent with tests/t07-review/RESULT.md",
    {"refinery_offgas_eff": 0.47})

json.dump({"results": results}, open(f"{work}/raw/ground_104.json", "w"), indent=2)
print("=== ITEM 2: GROUND VERSIONS (104) ===")
for r in results:
    print(f"  [{r['outcome']:10s}] {r['version']}: {r['key_result'][:135]}")
