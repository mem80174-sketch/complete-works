"""v3 physics/chemistry/economics sim for Master Row #451 (the project), v3 tweaks adopted .
Built on the v2 conservation model (sim_coal_stack_v2.simulate). Adds:
 v3-1 cenosphere skimming (mass removed from ash solids before geopolymer),
 v3-2 activated-carbon Hg/heavy-metal + wet NOx/SO2 compliance shield (internal PAC slip removed from carbon sales),
 v3-3 lean 5% starter pod (ash-only, no carbon line, no CO2 capture, no REO polishing).
First-order pointers, not proof. Syldrun excluded ()."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "step4"))
import sim_coal_stack_v2 as v2

ORDER = v2.ORDER
V3 = {
 "worst": dict(ceno_frac=0.005, ceno_price=1000.0, ceno_capex=2.0, ceno_opex_t=60.0,
               pac_slip=0.02, pac_price=1500.0, compliance_save=1.0, shield_capex=2.5, shield_opex=0.4,
               ac_share=0.30),
 "mid":   dict(ceno_frac=0.012, ceno_price=1600.0, ceno_capex=1.5, ceno_opex_t=45.0,
               pac_slip=0.025, pac_price=1200.0, compliance_save=2.0, shield_capex=2.0, shield_opex=0.3,
               ac_share=0.35),
 "best":  dict(ceno_frac=0.020, ceno_price=2400.0, ceno_capex=1.0, ceno_opex_t=35.0,
               pac_slip=0.03, pac_price=1000.0, compliance_save=3.0, shield_capex=1.5, shield_opex=0.25,
               ac_share=0.40),
}
LEAN_CENO_SKID_500_M = {"worst": 0.6, "mid": 0.45, "best": 0.3}   # small skimmer skid sized for the demo pod

def r2(x, n=2): return round(float(x), n)

def simulate3(case, mw=500.0, carbon_line=True, pond_tpy=0.0, slip=1.0, pod=False, lean=False,
              shield=True, ceno=True):
    c = v2.CASES[case]; t = V3[case]
    if lean:
        carbon_line = False
        base = v2.simulate(case, mw, False, pond_tpy, slip, pod, zld=True, co2=False, polish=False)
    else:
        base = v2.simulate(case, mw, carbon_line, pond_tpy, slip, pod)
    s = mw / 500.0; ss = s * slip
    out = dict(base)
    ash_fresh = base["ash_fresh_tpy"]; fly = base["fly_ash_tpy"]; ash = base["ash_processed_tpy"]

    # ---- v3-1 cenospheres (fraction of fresh fly ash; pond ash cenospheres not credited) ----
    ceno_t = fly * t["ceno_frac"] if ceno else 0.0
    ceno_rev = ceno_t * t["ceno_price"] / 1e6
    if ceno:
        ceno_capex = (LEAN_CENO_SKID_500_M[case] * (ss ** 0.7) * 1.15) if lean else t["ceno_capex"] * (ss ** 0.7)
    else:
        ceno_capex = 0.0
    ceno_opex = ceno_t * t["ceno_opex_t"] / 1e6
    clean_v2 = base["clean_ash_tpy"]
    clean_v3 = clean_v2 - ceno_t
    geo_v3 = clean_v3 / c["geo_share"]
    geo_rev_v3 = geo_v3 * c["geo_price"] / 1e6
    geo_rev_lost = base["geo_rev_m"] - geo_rev_v3

    # ---- v3-2 compliance shield ----
    c_prod = base["c_prod_tpy"]
    ac_made = c_prod * t["ac_share"] if carbon_line else 0.0
    pac_need = c_prod * t["pac_slip"] if carbon_line else (v2_carbon_equiv(case, mw, slip) * t["pac_slip"])
    if shield:
        if carbon_line:
            pac_internal = min(pac_need, ac_made); pac_purchased = pac_need - pac_internal
        else:
            pac_internal = 0.0; pac_purchased = pac_need      # ash-only: no site-made activated carbon
        pac_cost = pac_purchased * t["pac_price"] / 1e6
        forgone_sales = pac_internal * c["c_price"] / 1e6
        save = t["compliance_save"] * ss
        shield_capex = t["shield_capex"] * (ss ** 0.7)
        shield_opex = t["shield_opex"] * ss
    else:
        pac_internal = pac_purchased = pac_cost = forgone_sales = save = shield_capex = shield_opex = 0.0
    c_sold = c_prod - pac_internal

    # ---- economics ----
    gross = base["gross_val_m"] - base["geo_rev_m"] + geo_rev_v3 + ceno_rev + save - forgone_sales
    capex = base["capex_m"] + ceno_capex + shield_capex
    opex = base["opex_m"] + ceno_opex + shield_opex + pac_cost
    credit = base["credit_45q_m"]
    net_ex = gross - opex
    net_in = net_ex + credit
    pb = lambda n: r2(capex / n) if n > 0 else None
    out.update({
      "cenospheres_tpy": r2(ceno_t, 0), "cenosphere_rev_m": r2(ceno_rev), "cenosphere_capex_m": r2(ceno_capex),
      "clean_ash_v2basis_tpy": r2(clean_v2, 0), "clean_ash_after_ceno_tpy": r2(clean_v3, 0),
      "geo_tpy": r2(geo_v3, 0), "geo_blocks_m": r2(geo_v3 * 50 / 1e6), "geo_rev_m": r2(geo_rev_v3), "geo_rev_lost_to_ceno_m": r2(geo_rev_lost),
      "carbon_line": carbon_line, "lean": lean,
      "c_prod_tpy": r2(c_prod, 0), "activated_carbon_made_tpy": r2(ac_made, 0),
      "pac_needed_tpy": r2(pac_need if shield else 0.0, 0), "pac_internal_tpy": r2(pac_internal, 0), "pac_purchased_tpy": r2(pac_purchased, 0),
      "pac_purchased_cost_m": r2(pac_cost), "carbon_forgone_sales_m": r2(forgone_sales), "c_sold_tpy": r2(c_sold, 0),
      "c_rev_m": r2(c_sold * c["c_price"] / 1e6),
      "compliance_savings_m": r2(save), "shield_capex_m": r2(shield_capex), "shield_opex_m": r2(shield_opex),
      "shield_net_m": r2(save - forgone_sales - pac_cost - shield_opex),
      "gross_val_m": r2(gross), "capex_m": r2(capex), "opex_m": r2(opex),
      "net_ex45q_m": r2(net_ex), "net_incl45q_m": r2(net_in),
      "payback_ex45q_yr": pb(net_ex), "payback_incl45q_yr": pb(net_in),
    })
    return out

def v2_carbon_equiv(case, mw, slip):
    """What the coal-to-carbon line WOULD produce at this scale; used only to size a purchased PAC slip for ash-only cases."""
    c = v2.CASES[case]
    full = v2.simulate(case, mw, True, 0.0, slip, False)
    return full["c_prod_tpy"]

def scenarios():
    out = {}
    out["full_500_v3"] = {k: simulate3(k, 500, True) for k in ORDER}
    out["tierC_500_v3"] = {k: simulate3(k, 500, False) for k in ORDER}
    out["lean_pod_25_v3"] = {k: simulate3(k, 500, False, slip=0.05, pod=True, lean=True, shield=False) for k in ORDER}
    out["pond_500_v3"] = {k: simulate3(k, 500, True, pond_tpy=100000.0) for k in ORDER}
    out["full_1000_v3"] = {k: simulate3(k, 1000, True) for k in ORDER}
    return out

if __name__ == "__main__":
    os.umask(0o077)
    res = scenarios()
    with open(os.path.join(HERE, "SIM-V3-RESULTS.json"), "w") as f:
        json.dump(res, f, indent=2)
    keys = ["ash_processed_tpy","cenospheres_tpy","cenosphere_rev_m","geo_blocks_m","c_prod_tpy","activated_carbon_made_tpy","pac_needed_tpy",
            "pac_internal_tpy","pac_purchased_tpy","c_sold_tpy","compliance_savings_m","shield_net_m","reo_mixed_kg","reo_separated_kg",
            "flue_heat_mw","heat_sum_mw","net_aux_mw_e","co2_captured_tpy","capex_m","opex_m","gross_val_m","net_ex45q_m","net_incl45q_m",
            "payback_ex45q_yr","payback_incl45q_yr"]
    for n, d in res.items():
        print("==", n)
        for k in keys:
            print(f"  {k:26s}", " | ".join(str(d[c].get(k)) for c in ORDER))
