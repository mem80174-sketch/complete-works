"""Heat-activated split cells: whole-system test of the full unfiled design, the
single cell types, the reactant arrangements, the filed heat-storage version and
the chip or rack heat case."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))  # overwritten by storage_model.HERE on import
sys.path.insert(0, os.path.join(HERE, "..", "common"))
from storage_model import *
HERE = os.path.dirname(os.path.abspath(__file__))

IN = json.load(open(os.path.join(HERE, "..", "common", "inputs.json")))
S = IN["split_cells"]

def g(d, k):
    return d[k]["value"]

ASR_REF = g(S, "asr_ref_800C_ohm_cm2")
EA = g(S, "asr_activation_eV")
J = g(S, "current_density_Acm2")
T_DIS = g(S, "discharge_h")
T_CHG = g(S, "charge_h")
CONV = g(S, "converter_eff")
AUX = g(S, "aux_frac")
WH_L = g(S, "stack_Wh_per_L")
KG_L = g(S, "stack_kg_per_L")
INS = g(S, "insulation_m")
K_INS = g(S, "insulation_k_WmK")
EFF_EXH = g(S, "exhaust_effectiveness")
LFP_RTE = IN["baselines"]["lfp_rte"]["value"]

# Conducting ranges from the draft: oxide-ion 600 to 1000 C, proton 400 to 600 C.
# Each cell type is anchored at its own published-type operating point, not extrapolated
# across types. Oxide-ion cells: 0.30 ohm cm2 at 800 C. Proton ceramic cells: ASR at 550 C
# fitted so the model reproduces the published 82.9 percent cell RTE at 550 C, 0.2 C.
ZONES = {"oxide": (600.0, 1000.0), "proton": (400.0, 600.0)}
ASR_P_550 = float(os.environ.get("ASR_P_550", "1.0"))
EA_P = 0.6

def zone_asr(zone, Tc):
    if zone == "oxide":
        return asr(Tc, ASR_REF, 800.0, EA)
    return asr(Tc, ASR_P_550, 550.0, EA_P)

def cell_operating_T(zone, T_exh):
    lo, hi = ZONES[zone]
    if T_exh < lo:
        return None
    return min(T_exh, hi) - 25.0   # stack sits a little below the gas

def stack_geometry(E_kWh, wh_l=WH_L, ins=INS):
    V = E_kWh*1000/wh_l/1000.0  # m3
    # outer area includes insulation thickness
    a = (V/2.0)**(1/3.0)
    dims = (a + 2*ins, a + 2*ins, 2*a + 2*ins)
    A = 2*(dims[0]*dims[1] + dims[0]*dims[2] + dims[1]*dims[2])
    return V, A

def standby_loss_kW(E_kWh, T_cell, T_amb=25.0, ins=INS, k_ins=K_INS, wh_l=WH_L):
    V, A = stack_geometry(E_kWh, wh_l, ins)
    q, Ts = heat_loss_W(T_cell, T_amb, A, ins, k_ins)
    return q/1000.0, A

def cell_cycle(T_cell, zone="oxide", j=J, asr_ref=ASR_REF, t_dis=T_DIS, t_chg=T_CHG, pair="FeO"):
    if zone == "oxide":
        return split_cell_cycle(T_cell, j, asr_ref, t_dis, t_chg, pair=pair)
    return split_cell_cycle(T_cell, j, ASR_P_550, t_dis, t_chg, pair=pair, T_ref=550.0, Ea_eV=EA_P)

def system_cycle(E_kWh, T_cell, zone, host_runs_h=24.0, cycle_h=None, j=J, asr_ref=ASR_REF,
                 t_dis=T_DIS, t_chg=T_CHG, ins=INS, wh_l=WH_L, arrangement="one_and_one",
                 keep_hot_when_idle=True, heat_store_fitted=False):
    """One full cycle delivering E_kWh. Heat needed to stay hot is counted.
    Host heat is credited only while the host runs; otherwise an electric heater pays."""
    c = cell_cycle(T_cell, zone, j, asr_ref, t_dis, t_chg)
    if c is None:
        return None
    cyc = cycle_h or (t_dis + t_chg)
    # scale per-area results to E_kWh delivered
    scale = E_kWh*1000.0/c["E_out"]     # cm2 of active area
    E_out = E_kWh
    E_in = c["E_in"]*scale/1000.0
    heat_dis = c["heat_dis"]*scale/1000.0
    heat_chg_abs = c["heat_chg_absorbed"]*scale/1000.0
    loss_kW, A = standby_loss_kW(E_kWh, T_cell, ins=ins, wh_l=wh_l)
    # heat balance over the cycle: losses over whole cycle, minus discharge heat, plus charge heat absorbed
    # Time-step the stack temperature over the cycle: discharge, charge, idle.
    # Surplus heat above the operating temperature leaves through the jacket unless a
    # heat store is fitted; the heat store is credited separately (hold test).
    V, _ = stack_geometry(E_kWh, wh_l, ins)
    C_kWh_K = V*1000*KG_L*800.0/3.6e6
    dt = 0.05
    T = T_cell
    Q_ext = 0.0
    t = 0.0
    P_dis_heat = heat_dis/t_dis
    P_chg_heat = -heat_chg_abs/t_chg   # negative if absorbed
    while t < cyc - 1e-9:
        if t < t_dis:
            gen = P_dis_heat
        elif t < t_dis + t_chg:
            gen = P_chg_heat
        else:
            gen = 0.0
        T = T + (gen - loss_kW)*dt/C_kWh_K
        if T < T_cell:
            Q_ext += (T_cell - T)*C_kWh_K
            T = T_cell
        elif T > T_cell and not heat_store_fitted:
            T = T_cell   # surplus rejected
        t += dt
    Q_loss = loss_kW*cyc
    Q_need_hot = Q_ext
    # surplus heat (negative Q_need) leaves with the exhaust; not credited
    host_share = min(host_runs_h, cyc)/cyc
    Q_from_host = Q_need_hot*host_share
    Q_from_heater = Q_need_hot*(1 - host_share)
    aux = AUX*E_out + (0.01*E_out if arrangement == "open_side" else 0.0)
    E_in_total = E_in + Q_from_heater + aux
    return {"E_out_kWh": E_out, "E_in_cells_kWh": E_in, "cell_rte": c["rte_elec"],
            "Vd": c["Vd"], "Vc": c["Vc"], "E_rev": c["E_rev"], "E_tn": c["E_tn"],
            "asr": c["asr"], "area_m2": scale/1e4,
            "heat_loss_kW": loss_kW, "outer_area_m2": A, "heat_loss_kWh_cycle": Q_loss,
            "heat_released_discharge_kWh": heat_dis, "heat_absorbed_charge_kWh": heat_chg_abs,
            "heat_needed_to_stay_hot_kWh": Q_need_hot,
            "heat_from_host_kWh": Q_from_host, "heater_electric_kWh": Q_from_heater,
            "aux_kWh": aux, "rte_electric_incl_heat": E_out/E_in_total,
            "rte_counting_host_heat": E_out/(E_in_total + Q_from_host),
            "heat_share_of_output": Q_need_hot/E_out}

def exhaust_available_kW(mdot, T_in, T_min, eff=EFF_EXH):
    if T_in <= T_min:
        return 0.0
    return exhaust_heat_kW(mdot, T_in, T_min)*eff

def baseline_orc_to_battery(mdot, T_in, T_stack_out=120.0, lfp=LFP_RTE):
    """Strongest standard alternative for turning exhaust heat into stored electricity:
    ORC on the exhaust, electricity stored in an LFP battery."""
    if T_in <= T_stack_out + 30:
        return 0.0, 0.0
    Q = exhaust_heat_kW(mdot, T_in, T_stack_out)
    eta = orc_efficiency(T_in, T_stack_out)
    return Q*eta*lfp, eta

def baseline_teg_to_battery(mdot, T_in, T_out=150.0, ZT=1.0, lfp=LFP_RTE):
    Q = exhaust_heat_kW(mdot, T_in, T_out)
    Tm_hot = 0.5*(T_in + T_out) - 30.0
    eta = teg_efficiency(Tm_hot, 60.0, ZT)
    return Q*eta*lfp, eta

HOSTS = {
    "gas engine generator 100 kW": {"T": 480.0, "mdot": 0.15, "hours_day": 12.0},
    "gas turbine generator 1 MW": {"T": 500.0, "mdot": 4.0, "hours_day": 16.0},
    "gasoline car exhaust": {"T": 700.0, "mdot": 0.03, "hours_day": 2.0},
    "furnace or incinerator": {"T": 900.0, "mdot": 2.0, "hours_day": 24.0},
}

def zone_plan(version, T_in):
    """Which cell zones a version uses on a host with exhaust T_in."""
    if version == "graded":
        z = []
        if T_in >= 600: z.append("oxide")
        if T_in >= 400: z.append("proton")
        return z
    if version == "oxide_only":
        return ["oxide"] if T_in >= 600 else []
    if version == "proton_only":
        return ["proton"] if T_in >= 400 else []
    return []

def duct_share(version, T_in, T_floor=100.0):
    """Share of duct length (exponential cooling toward ambient) where the version's cells conduct."""
    zs = zone_plan(version, T_in)
    if not zs:
        return 0.0
    Ta = 25.0
    L = lambda T: math.log((T_in - Ta)/(T - Ta))
    total = L(T_floor)
    top = T_in
    used = 0.0
    for z in zs:
        lo, hi = ZONES[z]
        a = min(top, hi) if z == "oxide" else min(top, hi)
        b = lo
        if a > b:
            used += L(b) - L(a)
            top = b
    return used/total

def run():
    res = {"validation_note": "see ../common/validation.json"}
    # ---------- A. cell level round trip vs temperature ----------
    cell = []
    for zone in ["oxide", "proton"]:
        lo, hi = ZONES[zone]
        for Tc in range(int(lo), int(hi) + 1, 50):
            c = cell_cycle(Tc, zone)
            if c:
                cell.append({"zone": zone, "T_C": Tc, "asr": c["asr"], "Vd": c["Vd"], "Vc": c["Vc"],
                             "rte": c["rte_elec"], "E_rev": c["E_rev"], "E_tn": c["E_tn"],
                             "heat_absorbed_charge_frac_of_Etn": c["heat_chg_absorbed"]/(c["E_tn"]*c["q_Ahcm2"]),
                             "heat_share_ceiling": c["heat_share_ceiling"]})
    res["cell_level"] = cell

    # ---------- B. system round trip with heat to stay hot, host runs all day ----------
    syst = []
    for E in [10.0, 100.0, 1000.0]:
        for zone, Tc in [("proton", 450.0), ("proton", 550.0), ("oxide", 650.0), ("oxide", 750.0), ("oxide", 850.0)]:
            r = system_cycle(E, Tc, zone, host_runs_h=24.0)
            r.update({"E_kWh": E, "zone": zone, "T_cell": Tc, "ins_m": INS})
            syst.append(r)
    res["system_host_always_on"] = syst

    # sweep insulation and energy density for 100 kWh
    sweep = []
    for ins in [0.05, 0.10, 0.20]:
        for whl in [150, 300, 600]:
            for Tc, zone in [(450.0, "proton"), (750.0, "oxide")]:
                r = system_cycle(100.0, Tc, zone, ins=ins, wh_l=whl)
                sweep.append({"ins_m": ins, "Wh_per_L": whl, "T_cell": Tc, "heat_loss_kW": r["heat_loss_kW"],
                              "heat_needed_kWh": r["heat_needed_to_stay_hot_kWh"],
                              "rte": r["rte_electric_incl_heat"], "heat_share": r["heat_share_of_output"]})
    res["sweep_insulation_density"] = sweep

    # current density sweep
    js = []
    for j in [0.1, 0.25, 0.5]:
        for Tc, zone in [(450.0, "proton"), (750.0, "oxide")]:
            r = system_cycle(100.0, Tc, zone, j=j)
            if r is None:
                js.append({"j": j, "T_cell": Tc, "cannot_discharge": True}); continue
            js.append({"j": j, "T_cell": Tc, "cell_rte": r["cell_rte"], "rte": r["rte_electric_incl_heat"], "area_m2": r["area_m2"]})
    res["sweep_current"] = js

    # ---------- C. versions on each host ----------
    versions = {}
    for v in ["graded", "oxide_only", "proton_only"]:
        rows = []
        for hname, h in HOSTS.items():
            zs = zone_plan(v, h["T"])
            row = {"host": hname, "T_exhaust": h["T"], "zones": zs, "duct_share_conducting": duct_share(v, h["T"])}
            if zs:
                # size the store to what the exhaust can keep hot: iterate E so heat need = exhaust heat available
                per_zone = []
                for z in zs:
                    lo, hi = ZONES[z]
                    T_gas_zone = min(h["T"], hi)
                    Tc = T_gas_zone - 25.0
                    if z == "oxide":
                        T_min = 600.0
                        Q_av = exhaust_available_kW(h["mdot"], h["T"], 600.0)
                    else:
                        T_min = 400.0
                        T_start = min(h["T"], 600.0) if "oxide" in zs else h["T"]
                        Q_av = exhaust_available_kW(h["mdot"], T_start, 400.0)
                    # find E where heat needed equals available heat over a day, host running its hours
                    lo_E, hi_E = 0.01, 1e6
                    for _ in range(80):
                        mid = math.sqrt(lo_E*hi_E)
                        r = system_cycle(mid, Tc, z, host_runs_h=h["hours_day"], cycle_h=24.0)
                        if r["heat_needed_to_stay_hot_kWh"]/24.0 > Q_av:
                            hi_E = mid
                        else:
                            lo_E = mid
                    E_keep = lo_E
                    # store sized for daily cycling of the host's hours: energy throughput
                    r1 = system_cycle(100.0, Tc, z, host_runs_h=h["hours_day"], cycle_h=24.0)
                    per_zone.append({"zone": z, "T_cell": Tc, "exhaust_heat_available_kW": Q_av,
                                     "max_store_kept_hot_by_exhaust_kWh": E_keep,
                                     "rte_100kWh": r1["rte_electric_incl_heat"],
                                     "heat_needed_100kWh_kW": r1["heat_needed_to_stay_hot_kWh"]/24.0,
                                     "heater_100kWh_kWh": r1["heater_electric_kWh"],
                                     "cell_rte": r1["cell_rte"]})
                row["per_zone"] = per_zone
            orc, eta_orc = baseline_orc_to_battery(h["mdot"], h["T"])
            teg, eta_teg = baseline_teg_to_battery(h["mdot"], h["T"])
            row["baseline_orc_plus_lfp_kW_electric_stored"] = orc
            row["orc_eta"] = eta_orc
            row["baseline_teg_plus_lfp_kW"] = teg
            row["teg_eta"] = eta_teg
            rows.append(row)
        versions[v] = rows
    res["versions_on_hosts"] = versions

    # ---------- D. reactant arrangements ----------
    arr = []
    # Stored energy per kg of reactants. Iron: Fe -> FeO, 2 e, 55.845 g/mol.
    T = 750 + 273.15
    th = split_cell_thermo(750.0, "FeO")
    cap_fe_Ah_kg = 2*F/55.845/3.6
    for util in [0.5, 0.7]:
        e_fe = cap_fe_Ah_kg*util*th["E_rev"]
        # sealed H2/H2O shuttle: gas inventory small; oxygen held in the oxide
        # open side: oxygen from air, iron bed on one side
        # both-held gas: store H2 and O2 as gases in tanks (worst interpretation)
        # one-and-one solid: iron/iron oxide on one side, shuttle gas on the other
        for name, extra in [
            ("both-held, solid iron bed with sealed shuttle gas", {"inactive_ratio": 1.2, "note": "both reactants held as solids and shuttle gas inside sealed chambers"}),
            ("one-and-one, iron side and shuttle gas side", {"inactive_ratio": 1.3, "note": "separate sealed chambers, one more manifold"}),
            ("combo, several sections", {"inactive_ratio": 1.4, "note": "section walls and seals add mass"}),
            ("open-side, air electrode", {"inactive_ratio": 1.0, "note": "no sealed oxygen side, needs air flow"}),
        ]:
            e_react = e_fe
            e_sys = e_react/(1 + extra["inactive_ratio"])
            arr.append({"arrangement": name, "utilization": util, "Wh_per_kg_iron_at_Erev": e_react,
                        "inactive_to_iron_mass_ratio_assumed": extra["inactive_ratio"],
                        "system_Wh_per_kg_estimate": e_sys, "note": extra["note"]})
    # gas storage interpretation of both-held: H2 at 700 bar and O2
    # H2 LHV 120 MJ/kg but stored energy as electricity ~ 33 kWh/kg H2; tank 700 bar about 15 kg tank per kg H2
    e_h2_elec_kWhkg = 33.3*0.5  # fuel cell at ~50 percent
    arr.append({"arrangement": "both-held interpreted as stored hydrogen and oxygen gas",
                "system_Wh_per_kg_estimate": e_h2_elec_kWhkg*1000/(1 + 15 + 1.5),
                "note": "hydrogen tank about 15 kg per kg hydrogen, oxygen tank similar order; electricity at 50 percent"})
    res["reactant_arrangements"] = arr

    # ---------- E. reverse recharging: heat share paid by host ----------
    rev = []
    for Tc, zone in [(450.0, "proton"), (550.0, "proton"), (650.0, "oxide"), (750.0, "oxide"), (850.0, "oxide")]:
        c = cell_cycle(Tc, zone)
        th = split_cell_thermo(Tc)
        # share of recharge energy supplied as heat = heat absorbed / electric input, only if Vc < Etn
        share = max(c["heat_chg_absorbed"], 0.0)/c["E_in"]
        # compare with charging at thermoneutral or above
        rev.append({"T_cell": Tc, "zone": zone, "Vc": c["Vc"], "E_tn": c["E_tn"], "E_rev": c["E_rev"],
                    "heat_paid_share_of_electric_input": share,
                    "ceiling_heat_share": th["heat_share_ceiling"],
                    "charge_is_endothermic": c["Vc"] < c["E_tn"]})
    res["reverse_recharge"] = rev

    # ---------- F. heat-store hold after host stops ----------
    hold = []
    for E in [10.0, 100.0, 1000.0]:
        for Tc, zone, T_min in [(550.0, "proton", 400.0), (750.0, "oxide", 600.0)]:
            V, A = stack_geometry(E)
            m_stack = V*1000*KG_L
            cp = 800.0
            sensible_kWh = m_stack*cp*(Tc - T_min)/3.6e6
            loss_kW, _ = standby_loss_kW(E, 0.5*(Tc + T_min))
            for m_store in [0.0, 100.0, 1000.0]:
                latent_kWh = m_store*482.0/3600.0 if T_min >= 600 else 0.0  # NaCl only melts above 801 C, usable for oxide zone if store at 801+
                # for proton zone use a lower melting salt, assume 250 kJ/kg
                if T_min < 600:
                    latent_kWh = m_store*250.0/3600.0
                hrs = (sensible_kWh + latent_kWh)/loss_kW
                hold.append({"E_kWh": E, "zone": zone, "T_cell": Tc, "store_kg": m_store,
                             "sensible_kWh": sensible_kWh, "latent_kWh": latent_kWh,
                             "loss_kW": loss_kW, "hold_h": hrs})
    res["heat_store_hold"] = hold

    # ---------- G. chip or rack heat ----------
    chip = []
    for T_cool in [40.0, 60.0, 85.0]:
        for E in [10.0, 100.0]:
            # heat pump from coolant to 450 C (proton cell minimum zone)
            T_hot = 450.0 + 25
            cop_carnot = (T_hot + 273.15)/((T_hot + 273.15) - (T_cool + 273.15))
            cop = 0.4*cop_carnot
            loss_kW, A = standby_loss_kW(E, 450.0)
            r = system_cycle(E, 450.0, "proton", host_runs_h=24.0, cycle_h=24.0)
            Q_need_kW = r["heat_needed_to_stay_hot_kWh"]/24.0
            P_hp = Q_need_kW/cop
            # electric heater instead
            rte_hp = E/(r["E_in_cells_kWh"] + P_hp*24.0 + r["aux_kWh"])
            rte_heater = E/(r["E_in_cells_kWh"] + Q_need_kW*24.0 + r["aux_kWh"])
            chip.append({"coolant_C": T_cool, "E_kWh": E, "heat_needed_kW": Q_need_kW,
                         "heat_pump_cop_assumed": cop, "heat_pump_kW": P_hp,
                         "rte_with_heat_pump": rte_hp, "rte_with_electric_heater": rte_heater,
                         "lfp_rte": LFP_RTE})
    res["chip_rack_heat"] = chip

    # ---------- H. filed heat-storage version ----------
    filed = []
    for hname, h in HOSTS.items():
        # sealed thermal storage cells store heat; electricity only via Mode M thermoelectric
        for mode, eta in [("Mode C heat only", 0.0),
                          ("Mode M thermoelectric", teg_efficiency(0.5*(h["T"] + 150) - 30, 60, 1.0)),
                          ("Mode P heat, power and water", teg_efficiency(0.5*(h["T"] + 150) - 30, 60, 1.0))]:
            Q = exhaust_heat_kW(h["mdot"], h["T"], 150.0)
            filed.append({"host": hname, "mode": mode, "exhaust_heat_to_150C_kW": Q,
                          "electric_kW": Q*eta, "electric_share_of_exhaust_heat": eta})
        orc, eta = baseline_orc_to_battery(h["mdot"], h["T"])
        filed.append({"host": hname, "mode": "baseline ORC", "electric_kW_stored": orc, "orc_eta": eta})
    res["filed_heat_storage_version"] = filed

    # ---------- I. break-even: what cell RTE or heat loss would be needed ----------
    be = []
    for E in [10.0, 100.0, 1000.0]:
        for Tc, zone in [(450.0, "proton"), (750.0, "oxide")]:
            r = system_cycle(E, Tc, zone, host_runs_h=24.0, cycle_h=24.0)
            # RTE = E_out/(E_in_cells + heater + aux); host supplies heat. Required cell rte to match LFP:
            # E_out/(E_out/rte_cell + aux) = lfp -> rte_cell = ...
            aux = r["aux_kWh"]
            need = LFP_RTE/(1 - LFP_RTE*aux/E) if (1 - LFP_RTE*aux/E) > 0 else None
            be.append({"E_kWh": E, "T_cell": Tc, "cell_rte": r["cell_rte"], "system_rte": r["rte_electric_incl_heat"],
                       "cell_rte_needed_to_match_lfp": need,
                       "heat_needed_pct_of_output": 100*r["heat_share_of_output"]})
    res["break_even"] = be

    # ---------- J. combinations: hybrid fast buffer, super-battery SOFC exhaust ----------
    combos = {}
    # fast buffer: split cells sized to average load
    combos["fast_buffer_cell_area_ratio"] = {str(r): 1.0/r for r in [2, 3, 5, 10]}
    # SOFC exhaust of the super-battery as host: SOFC exhaust 300 to 400 C? assume 350 C after recuperation, up to 600 before
    sofc = []
    for T_ex in [350.0, 500.0, 650.0]:
        sofc.append({"sofc_exhaust_C": T_ex, "proton_zone_possible": T_ex >= 400, "oxide_zone_possible": T_ex >= 600})
    combos["super_battery_sofc_exhaust_as_host"] = sofc
    res["combinations"] = combos

    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    return res

if __name__ == "__main__":
    r = run()
    print("cell level")
    for c in r["cell_level"]:
        print(c["zone"], c["T_C"], "asr %.3f Vd %.3f Vc %.3f rte %.3f heat_in_chg %.3f" % (c["asr"], c["Vd"], c["Vc"], c["rte"], c["heat_absorbed_charge_frac_of_Etn"]))
    print("system")
    for s in r["system_host_always_on"]:
        print(s["E_kWh"], s["zone"], s["T_cell"], "loss kW %.2f heat need kWh %.1f rte %.3f cell rte %.3f" % (s["heat_loss_kW"], s["heat_needed_to_stay_hot_kWh"], s["rte_electric_incl_heat"], s["cell_rte"]))
    for v, rows in r["versions_on_hosts"].items():
        print("==", v)
        for row in rows:
            print(row["host"], row["zones"], "duct %.3f" % row["duct_share_conducting"], "orc kW %.1f" % row["baseline_orc_plus_lfp_kW_electric_stored"], "teg %.1f" % row["baseline_teg_plus_lfp_kW"])
            for p in row.get("per_zone", []):
                print("   ", p["zone"], "T %.0f" % p["T_cell"], "Qav %.1f kW" % p["exhaust_heat_available_kW"], "max store %.1f kWh" % p["max_store_kept_hot_by_exhaust_kWh"], "rte100 %.3f" % p["rte_100kWh"], "heater %.1f" % p["heater_100kWh_kWh"])
    print("reverse")
    for x in r["reverse_recharge"]:
        print(x)
    print("hold")
    for x in r["heat_store_hold"]:
        print(x["E_kWh"], x["zone"], x["store_kg"], "hold h %.1f" % x["hold_h"], "loss %.2f" % x["loss_kW"])
    print("chip")
    for x in r["chip_rack_heat"]:
        print(x)
    print("arr")
    for x in r["reactant_arrangements"]:
        print(x["arrangement"], x.get("utilization"), "%.0f" % x["system_Wh_per_kg_estimate"])
    print("filed")
    for x in r["filed_heat_storage_version"]:
        print(x)
    print("be")
    for x in r["break_even"]:
        print(x)
