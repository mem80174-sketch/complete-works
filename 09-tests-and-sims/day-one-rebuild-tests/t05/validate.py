"""Validation of the shared model on known cases."""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "common"))
from storage_model import *

out = {}
# 1. Water heat share vs the draft's NIST-JANAF table (draft section 6.4)
draft = {250: 10.7188, 400: 14.3402, 526.85: 17.4267, 600: 19.2114, 726.85: 22.2979}
w = {}
for Tc, ref in draft.items():
    dH, dG = water(Tc + 273.15)
    v = (dH - dG)/dH*100
    w[str(Tc)] = {"model_pct": v, "nist_janaf_pct": ref, "abs_err": abs(v - ref)}
out["water_heat_share"] = w
dH, dG = water(298.15)
out["water_298K"] = {"dH_kJ": dH/1000, "dG_kJ": dG/1000, "ref_dH_kJ": -241.826, "ref_dG_kJ": -228.582}

# 2. FeO and Fe3O4 formation vs standard tables
dH, dG = feo_oxidation(298.15)
out["FeO_298K"] = {"dH_kJ": dH/1000, "dG_kJ": dG/1000, "ref_dH_kJ": -272.0, "ref_dG_kJ": -251.4}
dH, dG = fe3o4_oxidation(298.15)
out["Fe3O4_298K_per_O"] = {"dH_kJ": dH/1000, "dG_kJ": dG/1000, "ref_dH_kJ": -1118.4/4, "ref_dG_kJ": -1015.4/4}
dH, dG = al_oxidation(298.15)
out["Al2O3_298K_per_Al"] = {"dH_kJ": dH/1000, "dG_kJ": dG/1000, "ref_dH_kJ": -1675.7/2, "ref_dG_kJ": -1582.3/2}

# 3. Published solid oxide iron-air battery: 550 C, RTE 82.9 percent at 0.2 C (Adv Sci 2022)
# Find the ASR that reproduces it, then check 500 C trend direction.
best = None
for asr_ref in [x/100 for x in range(5, 300)]:
    r = split_cell_cycle(550, 0.05, asr_ref, 2.5, 2.5)  # 0.2 C over 2.5 h half cycle; j chosen low
    if r and best is None or (r and abs(r["rte_elec"] - 0.829) < abs(best[1] - 0.829)):
        best = (asr_ref, r["rte_elec"])
out["soiab_published_550C"] = {"published_rte": 0.829, "model_rte_at_fit": best[1], "asr_800C_equiv_for_fit": best[0],
    "note": "cell-level fit only; current density of the published cell is not given in the abstract"}

# 4. Capacitor usable energy from full to half voltage = 75 percent
out["capacitor_usable_half_voltage"] = (1 - 0.25)

# 5. Heat loss sanity: bare surface vs insulated
q_ins, Ts = heat_loss_W(800, 25, 1.0, 0.10)
h = 5.0 + 0.8*SIG*((1073.15)**2 + 298.15**2)*(1073.15 + 298.15)
q_bare = h*(800-25)
out["heat_loss_1m2"] = {"insulated_100mm_W": q_ins, "bare_W": q_bare, "outer_surface_C": Ts}

# 6. Carnot limits
out["carnot_teg"] = {"teg_450_80_ZT1": teg_efficiency(450, 80, 1.0), "carnot": 1 - 353.15/723.15}

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "common", "validation.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
