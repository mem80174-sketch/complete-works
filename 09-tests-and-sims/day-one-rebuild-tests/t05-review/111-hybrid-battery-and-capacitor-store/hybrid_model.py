"""Hybrid battery and capacitor store (dossier 111), t05-review.
High-energy store (LFP energy cell, EVE LF105) paired with a fast store
(supercapacitor Maxwell 100 F or 3000 F, or lithium-ion capacitor JM Energy
3300 F or CAP-XX 220 F) sized to the pulse. High-power LFP (A123 26650) is the
strong battery-alone baseline.
Versions: battery alone, passive parallel, one converter on the fast store, two
converters, mode selector, split-cell high-energy side, large stationary case.
Fast analytic sizing with continuous sizes (fine grid plus refinement), checked
against a time-stepped circuit simulation.
"""
import os, sys, json, math, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()

CELLS = {
 "LFP_energy": {"name": "EVE LF105 LFP energy cell", "Ah": 105.0, "V": 3.2, "kg": 1.98,
   "R": 0.0005, "C_cont": 1.0, "C_max": 3.0, "cycles": 3500, "ns": 15},
 "LFP_power": {"name": "A123 ANR26650M1-B LFP power cell", "Ah": 2.5, "V": 3.3, "kg": 0.076,
   "R": 0.006, "C_cont": 20.0, "C_max": 48.0, "cycles": 4000, "ns": 15},
}
FAST = {
 "SC100": {"name": "Maxwell BCAP0100 2.7 V 100 F supercapacitor", "C": 100.0, "Vmax": 2.7, "Vmin": 1.35,
           "ESR": 0.008, "kg": 0.0211, "cycles": 500000, "ns": 18, "fam": "SC"},
 "SC3000": {"name": "Maxwell BCAP3000 2.7 V 3000 F supercapacitor", "C": 3000.0, "Vmax": 2.7, "Vmin": 1.35,
            "ESR": 0.00015, "kg": 0.475, "cycles": 1000000, "ns": 18, "fam": "SC"},
 "LIC3300": {"name": "JM Energy ULTIMO CPP3300S lithium-ion capacitor 3300 F", "C": 3300.0, "Vmax": 3.8,
             "Vmin": 2.2, "ESR": 0.0010, "kg": 0.5*3300.0*(3.8**2 - 2.2**2)/3600.0/13.0,
             "cycles": 100000, "ns": 13, "fam": "LIC"},
 "LIC220": {"name": "CAP-XX LY13R8 220 F lithium-ion capacitor", "C": 220.0, "Vmax": 3.8, "Vmin": 2.5,
            "ESR": 0.070, "kg": 0.0097, "cycles": 500000, "ns": 13, "fam": "LIC"},
}
for f in FAST.values():
    f["E_usable_cell_J"] = 0.5*f["C"]*(f["Vmax"]**2 - f["Vmin"]**2)
    f["E_rated_cell_J"] = 0.5*f["C"]*f["Vmax"]**2
    f["Whkg_usable"] = f["E_usable_cell_J"]/3600.0/f["kg"]

PACK_B = 1.30
PACK_C = 1.20
DOD = 0.80
ETA_C = 0.97
CONV_KG_KW = 0.5
T_AMB = 25.0
HA_PER_KG = 0.25/0.076
FADE_10K = 1.5
CRATE_EXP = 0.3      # assumed life sensitivity to RMS C-rate, swept
PRICE = {"LFP_energy_kWh": 115.0, "LFP_power_kWh": 200.0, "SC_kWh": 10000.0,
         "LIC_kWh": 15000.0, "conv_kW": 100.0, "electricity_kWh": 0.12}

def ocv_lfp(soc):
    return 3.20 + 0.10*soc + 0.15*max(soc - 0.9, 0)/0.1 - 0.25*max(0.1 - soc, 0)/0.1

def duty(name, P_avg, r, tp, mission_h=1.0, regen=0.0, stationary=False, period_mult=None):
    """Pulse tp at r*P_avg, rest at zero, period r*tp: average is P_avg.
    With regen, a regen pulse of regen*P_avg for tp ends the period."""
    period = tp*(period_mult or r) + (tp if regen > 0 else 0.0)
    rest = period - tp - (tp if regen > 0 else 0.0)
    # average check: (P_hi*tp - regen*P_avg*tp)/period = P_avg -> adjust period if regen
    if regen > 0:
        period = tp*(r - regen) * 1.0 + tp   # load pulse + regen pulse + rest
        # energy: r*P*tp - regen*P*tp = P_avg*period -> period = tp*(r - regen) ... plus? keep rest >= 0
        period = tp*(r - regen)
        rest = period - 2*tp
        if rest < 0:
            period = 2*tp; rest = 0.0
    return dict(name=name, P_avg=P_avg, r=r, tp=tp, period=period, P_hi=r*P_avg, P_lo=0.0,
                rest=rest, mission_h=mission_h, regen=regen, stationary=stationary)

def segments(d):
    s = [(d["tp"], d["P_hi"])]
    if d["rest"] > 0:
        s.append((d["rest"], d["P_lo"]))
    if d["regen"] > 0:
        s.append((d["tp"], -d["regen"]*d["P_avg"]))
    return s

class Pack:
    def __init__(s, cell, nb):
        c = CELLS[cell]; s.c = c; s.cell = cell; s.nb = nb
        s.R = c["R"]*c["ns"]/nb
        s.E_nom_Wh = c["Ah"]*c["V"]*c["ns"]*nb
        s.kg = c["kg"]*c["ns"]*nb*PACK_B
    def ocv(s, soc):
        return s.c["ns"]*ocv_lfp(soc)

def batt_current(pk, soc, P):
    V = pk.ocv(soc)
    disc = V*V - 4*pk.R*P
    if disc < 0:
        return None
    return (V - math.sqrt(disc))/(2*pk.R)

def thermal_rise(heat_W, kg_pack):
    return heat_W/max(HA_PER_KG*kg_pack/PACK_B, 1e-12)

def life_factor(T_mean, c_rms, exp=CRATE_EXP):
    fT = FADE_10K**(-(T_mean - T_AMB)/10.0)
    fC = max(c_rms, 0.05)**(-exp)
    return fT*fC

def evaluate_battery(pk, d):
    loss = 0.0; i2 = 0.0; ipk = 0.0; tt = 0.0
    for dt, P in segments(d):
        I = batt_current(pk, 0.5, P)
        if I is None:
            return {"fail": True}
        loss += I*I*pk.R*dt; i2 += I*I*dt; ipk = max(ipk, I); tt += dt
    loss_W = loss/tt
    irms = math.sqrt(i2/tt)
    T = T_AMB + thermal_rise(loss_W, pk.kg)
    c_rms = irms/(pk.c["Ah"]*pk.nb)
    E_del = d["P_avg"]*d["mission_h"]
    loss_Wh = loss_W*d["mission_h"]
    return {"fail": False, "batt_kg": pk.kg, "cap_kg": 0.0, "conv_kg": 0.0, "mass_kg": pk.kg,
            "E_nom_Wh": pk.E_nom_Wh, "loss_W_avg": loss_W, "loss_Wh": loss_Wh,
            "loss_frac": loss_Wh/(E_del + loss_Wh), "I_peak_cell_C": ipk/(pk.c["Ah"]*pk.nb),
            "C_rms": c_rms, "T_mean_C": T, "life_rel": life_factor(T, c_rms), "E_delivered_Wh": E_del}

def battery_alone(cell, d):
    one = Pack(cell, 1.0)
    nb_E = d["P_avg"]*d["mission_h"]/DOD/one.E_nom_Wh
    nb_I = nb_E
    for _ in range(400):
        pk = Pack(cell, nb_I)
        I = batt_current(pk, 0.10, d["P_hi"])
        if I is not None and I <= CELLS[cell]["C_max"]*CELLS[cell]["Ah"]*nb_I:
            break
        nb_I *= 1.03
    nb = max(nb_E, nb_I)
    m = evaluate_battery(Pack(cell, nb), d)
    m.update(nb=nb, sized_by="energy" if nb == nb_E else "peak current", cell=cell)
    m["cost_usd"] = cost_of(m, cell)
    return m

def fast_string(fk):
    f = FAST[fk]
    return {"E_J": f["E_usable_cell_J"]*f["ns"], "kg": f["kg"]*f["ns"]*PACK_C, "ESR": f["ESR"]*f["ns"],
            "Vmax": f["Vmax"]*f["ns"], "Vmin": f["Vmin"]*f["ns"],
            "C": f["C"]/f["ns"]}

def cost_of(m, cell, fk=None):
    c = m["E_nom_Wh"]/1000.0*(PRICE["LFP_energy_kWh"] if cell in ("LFP_energy", "split") else PRICE["LFP_power_kWh"])
    if fk and m.get("cap_kg", 0) > 0:
        f = FAST[fk]
        n_cells = m["cap_kg"]/PACK_C/f["kg"]
        c += n_cells*f["E_rated_cell_J"]/3.6e6*(PRICE["LIC_kWh"] if f["fam"] == "LIC" else PRICE["SC_kWh"])
    c += m.get("conv_kg", 0.0)/CONV_KG_KW*PRICE["conv_kW"]
    return c

def hybrid_converter(cell, fk, d, two=False, objective="mass", nc_grid=None):
    """Battery holds a flat power; fast store takes load above it and refills between pulses."""
    st = fast_string(fk)
    P_avg = d["P_avg"]; P_hi = d["P_hi"]; tp = d["tp"]; rest = d["rest"]; per = d["period"]
    Vavg = 0.5*(st["Vmax"] + st["Vmin"])
    if nc_grid is None:
        nc_grid = np.geomspace(1e-4, 2000.0, 240)
    best = None
    for nc in nc_grid:
        E_use = nc*st["E_J"]
        P_b = P_avg
        ok = True
        for _ in range(60):
            Pc = max(P_hi - P_b, 0.0)
            E_pulse = Pc*tp
            Ic = Pc/Vavg
            cap_loss_pulse = Ic*Ic*st["ESR"]/nc*tp
            E_from_cap = E_pulse/ETA_C + cap_loss_pulse       # energy leaving the fast store
            if E_from_cap > E_use:
                ok = False; break
            # capacitor terminal must stay above its minimum voltage while delivering Pc:
            # Vc_oc^2 - E_from_cap/(0.5*C) >= (Vmin + I*ESR)^2
            Cb = st["C"]*nc; Rb = st["ESR"]/nc
            Icb = Pc/max(st["Vmin"], 1.0)
            Vtop = st["Vmax"]*0.98
            Vlow2 = Vtop*Vtop - E_from_cap/(0.5*Cb)
            if Vlow2 <= 0 or math.sqrt(Vlow2) - Icb*Rb < st["Vmin"]:
                ok = False; break
            E_regen = d["regen"]*P_avg*tp*ETA_C if d["regen"] > 0 else 0.0
            E_refill_bus = max(E_from_cap - E_regen, 0.0)/ETA_C  # energy drawn from bus to refill
            # battery energy over period = load energy - regen + fast store losses + converter losses
            load_E = P_hi*tp + d["P_lo"]*rest - (d["regen"]*P_avg*tp if d["regen"] > 0 else 0.0)
            P_b_new = (load_E + (E_refill_bus - max(E_from_cap - E_regen, 0)) + (E_from_cap - E_pulse))/per
            if two:
                P_b_new = P_b_new/ETA_C
            if abs(P_b_new - P_b) < 1e-7*max(P_avg, 1e-9):
                P_b = P_b_new; break
            P_b = 0.5*(P_b + P_b_new)
        if not ok:
            continue
        P_refill = E_refill_bus/rest if rest > 0 else 0.0
        P_b_peak = P_b + (P_refill if rest > 0 else 0.0)*0.0 + 0.0
        # during rest the battery supplies rest load plus refill
        P_b_rest = d["P_lo"] + P_refill
        P_b_peak = max(P_b, P_b_rest)
        one = Pack(cell, 1.0) if cell in CELLS else None
        if one is None:
            continue
        nb = P_b*d["mission_h"]/DOD/one.E_nom_Wh
        nb = max(nb, 1e-6)
        for _ in range(400):
            pk = Pack(cell, nb)
            I = batt_current(pk, 0.10, P_b_peak)
            if I is not None and I <= CELLS[cell]["C_max"]*CELLS[cell]["Ah"]*nb:
                break
            nb *= 1.03
        pk = Pack(cell, nb)
        Ib = batt_current(pk, 0.5, P_b)
        if Ib is None:
            continue
        batt_loss = Ib*Ib*pk.R
        Pc = max(P_hi - P_b, 0.0)
        Ic = Pc/Vavg
        cap_loss = Ic*Ic*(st["ESR"]/nc)*(tp/per)
        Ir = P_refill/Vavg
        cap_loss += Ir*Ir*(st["ESR"]/nc)*(rest/per)
        conv_loss = Pc*(1/ETA_C - 1)*(tp/per) + P_refill*(1 - ETA_C)*(rest/per)
        if two:
            conv_loss += P_b*(1/ETA_C - 1)
        loss_W = batt_loss + cap_loss + conv_loss
        cap_kg = nc*st["kg"]
        conv_kg = CONV_KG_KW*(Pc/ETA_C)/1000.0 + (CONV_KG_KW*P_b/1000.0 if two else 0.0)
        mass = pk.kg + cap_kg + conv_kg
        E_del = P_avg*d["mission_h"]
        loss_Wh = loss_W*d["mission_h"]
        c_rms = Ib/(CELLS[cell]["Ah"]*nb)
        T = T_AMB + thermal_rise(batt_loss, pk.kg)
        m = {"fail": False, "cell": cell, "fast": fk, "nb": nb, "nc": nc, "batt_kg": pk.kg, "cap_kg": cap_kg,
             "conv_kg": conv_kg, "mass_kg": mass, "E_nom_Wh": pk.E_nom_Wh, "loss_W_avg": loss_W,
             "loss_Wh": loss_Wh, "loss_frac": loss_Wh/(E_del + loss_Wh), "batt_loss_W": batt_loss,
             "cap_loss_W": cap_loss, "conv_loss_W": conv_loss, "P_batt_W": P_b, "C_rms": c_rms,
             "T_mean_C": T, "life_rel": life_factor(T, c_rms), "E_delivered_Wh": E_del}
        m["cost_usd"] = cost_of(m, cell, fk)
        key = m["mass_kg"] if objective == "mass" else m["cost_usd"]
        if best is None or key < best[0]:
            best = (key, m)
    if best is None:
        return None
    # local refinement around the best nc
    nc0 = best[1]["nc"]
    fine = np.linspace(nc0/1.15, nc0*1.15, 61)
    r2 = hybrid_converter_eval_grid(cell, fk, d, two, objective, fine)
    if r2 is not None and (r2["mass_kg"] if objective == "mass" else r2["cost_usd"]) < best[0]:
        return r2
    return best[1]

def hybrid_converter_eval_grid(cell, fk, d, two, objective, grid):
    # same as hybrid_converter but without recursion
    import types
    return _hybrid_grid(cell, fk, d, two, objective, grid)

def _hybrid_grid(cell, fk, d, two, objective, grid):
    st = fast_string(fk)
    P_avg = d["P_avg"]; P_hi = d["P_hi"]; tp = d["tp"]; rest = d["rest"]; per = d["period"]
    Vavg = 0.5*(st["Vmax"] + st["Vmin"])
    best = None
    for nc in grid:
        E_use = nc*st["E_J"]
        P_b = P_avg; ok = True
        for _ in range(60):
            Pc = max(P_hi - P_b, 0.0)
            E_pulse = Pc*tp
            Ic = Pc/Vavg
            cap_loss_pulse = Ic*Ic*st["ESR"]/nc*tp
            E_from_cap = E_pulse/ETA_C + cap_loss_pulse
            if E_from_cap > E_use:
                ok = False; break
            # capacitor terminal must stay above its minimum voltage while delivering Pc:
            # Vc_oc^2 - E_from_cap/(0.5*C) >= (Vmin + I*ESR)^2
            Cb = st["C"]*nc; Rb = st["ESR"]/nc
            Icb = Pc/max(st["Vmin"], 1.0)
            Vtop = st["Vmax"]*0.98
            Vlow2 = Vtop*Vtop - E_from_cap/(0.5*Cb)
            if Vlow2 <= 0 or math.sqrt(Vlow2) - Icb*Rb < st["Vmin"]:
                ok = False; break
            E_regen = d["regen"]*P_avg*tp*ETA_C if d["regen"] > 0 else 0.0
            E_refill_bus = max(E_from_cap - E_regen, 0.0)/ETA_C
            load_E = P_hi*tp + d["P_lo"]*rest - (d["regen"]*P_avg*tp if d["regen"] > 0 else 0)
            P_b_new = (load_E + (E_refill_bus - max(E_from_cap - E_regen, 0)) + (E_from_cap - E_pulse))/per
            if two:
                P_b_new = P_b_new/ETA_C
            if abs(P_b_new - P_b) < 1e-7*max(P_avg, 1e-9):
                P_b = P_b_new; break
            P_b = 0.5*(P_b + P_b_new)
        if not ok:
            continue
        P_refill = E_refill_bus/rest if rest > 0 else 0.0
        P_b_peak = max(P_b, d["P_lo"] + P_refill)
        one = Pack(cell, 1.0)
        nb = max(P_b*d["mission_h"]/DOD/one.E_nom_Wh, 1e-6)
        for _ in range(400):
            pk = Pack(cell, nb)
            I = batt_current(pk, 0.10, P_b_peak)
            if I is not None and I <= CELLS[cell]["C_max"]*CELLS[cell]["Ah"]*nb:
                break
            nb *= 1.03
        pk = Pack(cell, nb)
        Ib = batt_current(pk, 0.5, P_b)
        if Ib is None:
            continue
        batt_loss = Ib*Ib*pk.R
        Pc = max(P_hi - P_b, 0.0)
        Ic = Pc/Vavg
        cap_loss = Ic*Ic*(st["ESR"]/nc)*(tp/per) 
        Ir = P_refill/Vavg
        cap_loss += Ir*Ir*(st["ESR"]/nc)*(rest/per)
        conv_loss = Pc*(1/ETA_C - 1)*(tp/per) + P_refill*(1 - ETA_C)*(rest/per)
        if two:
            conv_loss += P_b*(1/ETA_C - 1)
        loss_W = batt_loss + cap_loss + conv_loss
        cap_kg = nc*st["kg"]
        conv_kg = CONV_KG_KW*(Pc/ETA_C)/1000.0 + (CONV_KG_KW*P_b/1000.0 if two else 0.0)
        E_del = P_avg*d["mission_h"]
        loss_Wh = loss_W*d["mission_h"]
        c_rms = Ib/(CELLS[cell]["Ah"]*nb)
        T = T_AMB + thermal_rise(batt_loss, pk.kg)
        m = {"fail": False, "cell": cell, "fast": fk, "nb": nb, "nc": nc, "batt_kg": pk.kg, "cap_kg": cap_kg,
             "conv_kg": conv_kg, "mass_kg": pk.kg + cap_kg + conv_kg, "E_nom_Wh": pk.E_nom_Wh,
             "loss_W_avg": loss_W, "loss_Wh": loss_Wh, "loss_frac": loss_Wh/(E_del + loss_Wh),
             "batt_loss_W": batt_loss, "cap_loss_W": cap_loss, "conv_loss_W": conv_loss, "P_batt_W": P_b,
             "C_rms": c_rms, "T_mean_C": T, "life_rel": life_factor(T, c_rms), "E_delivered_Wh": E_del}
        m["cost_usd"] = cost_of(m, cell, fk)
        key = m["mass_kg"] if objective == "mass" else m["cost_usd"]
        if best is None or key < best[0]:
            best = (key, m)
    return None if best is None else best[1]

# ---------------------------------------------------------------- circuit simulation check
def circuit_check(kind, cell, fk, d, nb, nc, cycles=6, steps_per_pulse=40):
    """Time-stepped circuit. kind: battery, passive, one_conv, two_conv.
    Battery: OCV(soc) - I*R. Capacitor: V - I*ESR, dV = -I/C.
    one_conv: battery on the bus; converter holds battery power at the flat level P_b,
    fast store supplies the rest; between pulses the fast store is refilled toward its top
    voltage with the energy it spent, spread over the rest.
    passive: both on one bus, bus voltage from the quadratic node equation."""
    dt = min(d["tp"]/steps_per_pulse, 0.05)
    pk = Pack(cell, nb)
    soc = 0.8
    st = fast_string(fk) if fk else None
    Vc = st["Vmax"]*0.98 if st else None
    C = st["C"]*nc if st else None
    ESR = st["ESR"]/nc if st else None
    t = 0.0; T_end = cycles*d["period"]
    E_load = 0.0; E_loss = 0.0; E_b = 0.0
    Ib_max = 0.0; Vc_min = Vc if Vc else 0; fail = False
    # flat battery level from analytic energy balance
    P_b = d["P_avg"]
    spent = 0.0; refill_rate = 0.0; was_pulse = False
    while t < T_end - 1e-12:
        P = profile(d, t)
        ph = t % d["period"]
        Vb = pk.ocv(soc)
        if kind == "battery":
            I = batt_current(pk, soc, P)
            if I is None: fail = True; break
            E_loss += I*I*pk.R*dt; Ib = I
        elif kind == "passive":
            Rb = pk.R; Rc = ESR
            A = 1/Rb + 1/Rc; B = -(Vb/Rb + Vc/Rc)
            disc = B*B - 4*A*P
            if disc < 0: fail = True; break
            V = (-B + math.sqrt(disc))/(2*A)
            Ib = (Vb - V)/Rb; Ic = (Vc - V)/Rc
            Vc -= Ic*dt/C
            E_loss += (Ib*Ib*Rb + Ic*Ic*Rc)*dt
        else:
            two = kind == "two_conv"
            in_pulse = ph < d["tp"] and P > P_b
            if in_pulse:
                P_c_bus = P - P_b*(ETA_C if two else 1.0)
                P_c = P_c_bus/ETA_C
            else:
                # refill: draw spent energy back over the rest of the period
                t_rest = max(d["period"] - d["tp"], dt)
                if was_pulse:
                    refill_rate = spent/t_rest if spent > 0 else 0.0
                P_refill_bus = refill_rate if spent > 0 else 0.0
                P_c_bus = P - P_b*(ETA_C if two else 1.0) if P >= 0 else P
                if P < 0:
                    P_c_bus = P - P_b*(ETA_C if two else 1.0)
                P_c = -P_refill_bus   # spent already counts energy leaving the capacitor
                spent_next = max(spent - P_refill_bus*dt, 0.0)
            # capacitor current from P_c = (Vc - Ic*ESR)*Ic
            disc = Vc*Vc - 4*ESR*P_c
            if disc < 0: fail = "cap power"; break
            Ic = (Vc - math.sqrt(disc))/(2*ESR)
            if in_pulse:
                spent += (P_c)*dt
            else:
                spent = spent_next
            Vc -= Ic*dt/C
            was_pulse = in_pulse
            P_b_term = P_b if not two else P_b
            Ib = batt_current(pk, soc, P_b_term)
            if Ib is None: fail = "batt current at t=%.2f soc=%.3f" % (t, soc); break
            E_loss += Ib*Ib*pk.R*dt + Ic*Ic*ESR*dt
            if in_pulse:
                E_loss += abs(P_c - P_c_bus)*dt
            else:
                E_loss += abs(P_refill_bus)*(1 - ETA_C)*dt
            if two:
                E_loss += abs(P_b)*(1/ETA_C - 1)*dt
            if Vc < st["Vmin"]:
                fail = "cap vmin at t=%.2f" % t; break
            Vc_min = min(Vc_min, Vc)
        soc -= Ib*dt/3600.0/(CELLS[cell]["Ah"]*nb)
        Ib_max = max(Ib_max, Ib)
        E_load += P*dt
        t += dt
    if fail:
        return {"fail": fail, "Vc_min": Vc_min}
    return {"fail": False, "E_load_Wh": E_load/3600, "loss_Wh": E_loss/3600,
            "loss_frac": E_loss/(E_load + E_loss) if E_load > 0 else None,
            "Ib_max_cell_C": Ib_max/(CELLS[cell]["Ah"]*nb), "soc_end": soc,
            "Vc_min": Vc_min, "Vc_end": Vc}

def profile(d, t):
    ph = t % d["period"]
    if ph < d["tp"]:
        return d["P_hi"]
    if d["regen"] > 0 and ph >= d["period"] - d["tp"]:
        return -d["regen"]*d["P_avg"]
    return d["P_lo"]

# ---------------------------------------------------------------- passive parallel, by circuit simulation
def passive_sim(cell, fk, d, nb, nc, cycles=4, spp=30):
    dt = d["tp"]/spp
    pk = Pack(cell, nb)
    st = fast_string(fk)
    C = st["C"]*nc; Rc = st["ESR"]/nc
    soc = 0.8
    Vb0 = pk.ocv(soc)
    Vc = Vb0
    t = 0.0; E_load = 0.0; E_loss = 0.0; Ib_max = 0.0; i2 = 0.0; tt = 0.0
    # settle capacitor to battery voltage first
    for _ in range(int(2.0/dt)):
        Vb = pk.ocv(soc)
        Ic = (Vc - Vb)/(Rc + pk.R)
        Vc -= Ic*dt/C
    while t < cycles*d["period"] - 1e-12:
        P = profile(d, t)
        Vb = pk.ocv(soc)
        Rb = pk.R
        A = 1/Rb + 1/Rc; B = -(Vb/Rb + Vc/Rc)
        disc = B*B - 4*A*P
        if disc < 0:
            return {"fail": True}
        V = (-B + math.sqrt(disc))/(2*A)
        Ib = (Vb - V)/Rb; Ic = (Vc - V)/Rc
        Vc -= Ic*dt/C
        soc -= Ib*dt/3600.0/(CELLS[cell]["Ah"]*nb)
        E_loss += (Ib*Ib*Rb + Ic*Ic*Rc)*dt
        E_load += P*dt
        Ib_max = max(Ib_max, Ib); i2 += Ib*Ib*dt; tt += dt
        if V < 0.5*pk.ocv(0.1):
            return {"fail": True}
        t += dt
    if soc < 0.1:
        return {"fail": True}
    pk_kg = pk.kg
    loss_W = E_loss/tt
    T = T_AMB + thermal_rise(loss_W, pk_kg)
    c_rms = math.sqrt(i2/tt)/(CELLS[cell]["Ah"]*nb)
    cap_kg = nc*st["kg"]
    m = {"fail": False, "cell": cell, "fast": fk, "nb": nb, "nc": nc, "batt_kg": pk_kg, "cap_kg": cap_kg,
         "conv_kg": 0.0, "mass_kg": pk_kg + cap_kg, "E_nom_Wh": pk.E_nom_Wh,
         "loss_W_avg": loss_W, "loss_frac": E_loss/(E_load + E_loss) if E_load > 0 else None,
         "I_peak_cell_C": Ib_max/(CELLS[cell]["Ah"]*nb), "C_rms": c_rms, "T_mean_C": T,
         "life_rel": life_factor(T, c_rms), "soc_end": soc}
    m["cost_usd"] = cost_of(m, cell, fk)
    return m

def passive_search(cell, fk, d, objective="mass"):
    """Battery must hold the mission energy; capacitor added in parallel. Grid over nb and nc,
    feasibility from the circuit simulation (peak cell current within max C, SOC above 10 percent)."""
    one = Pack(cell, 1.0)
    nb_E = d["P_avg"]*d["mission_h"]/DOD/one.E_nom_Wh
    best = None
    for nb in nb_E*np.geomspace(1.0, 40.0, 28):
        for nc in np.concatenate([[1e-3], np.geomspace(1e-2, 300, 22)]):
            m = passive_sim(cell, fk, d, nb, nc)
            if m["fail"] or m["I_peak_cell_C"] > CELLS[cell]["C_max"]:
                continue
            key = m["mass_kg"] if objective == "mass" else m["cost_usd"]
            if best is None or key < best[0]:
                best = (key, m)
    return None if best is None else best[1]

def hybrid_checked(cell, fk, d, two=False, objective="mass"):
    """Analytic minimum, then raised until the circuit simulation completes the duty
    with the fast store inside its voltage window. Returns the checked design."""
    h = hybrid_converter(cell, fk, d, two=two, objective=objective)
    if h is None:
        return None
    nc = h["nc"]
    kind = "two_conv" if two else "one_conv"
    for _ in range(40):
        c = circuit_check(kind, cell, fk, d, h["nb"], nc, cycles=3)
        if not c["fail"]:
            m = _hybrid_grid(cell, fk, d, two, objective, [nc])
            if m is None:
                m = dict(h)
            m["nc"] = nc
            m["circuit_loss_frac"] = c.get("loss_frac")
            m["nc_analytic"] = h["nc"]
            m["circuit_checked"] = True
            return m
        nc *= 1.05
    return None
