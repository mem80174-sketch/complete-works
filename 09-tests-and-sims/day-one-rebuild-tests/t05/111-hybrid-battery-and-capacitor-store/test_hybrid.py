"""Hybrid battery and capacitor store: circuit simulation of passive parallel,
one converter and two converters, against a high-power LFP pack alone and an
LFP energy pack alone, over pulsed duty cycles. Split-cell high-energy side is
taken from the split-cell test."""
import sys, os, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
from storage_model import *
HERE = os.path.dirname(os.path.abspath(__file__))
IN = json.load(open(os.path.join(HERE, "..", "common", "inputs.json")))
H = IN["hybrid"]

PC = H["lfp_power_cell"]     # high-power LFP 26650
EC = H["lfp_energy_cell"]    # LFP energy cell
SC = H["supercap_cell"]
ETA_C = H["converter_eff"]["value"]
CONV_KG_KW = H["converter_kg_per_kW"]["value"]
CP = H["cell_cp_JkgK"]["value"]
HA_PC = H["cell_hA_W_per_K_power_cell"]["value"]
FADE = H["fade_factor_per_10K"]["value"]
PACK_FACTOR = 1.3   # pack mass / cell mass, assumed
T_AMB = 25.0

def ocv_lfp(soc):
    # flat LFP curve with ends
    return 3.20 + 0.10*soc + 0.15*max(soc - 0.9, 0)/0.1 - 0.25*max(0.1 - soc, 0)/0.1

def duty(P_avg, r, tp, period_mult=6.0, regen=0.0):
    """Pulse tp at r*P_avg, then rest so the average equals P_avg. Optional regen pulse."""
    period = tp*period_mult
    P_hi = r*P_avg
    rest = period - tp
    P_lo = (P_avg*period - P_hi*tp)/(rest) if rest > 0 else P_avg
    return {"P_avg": P_avg, "r": r, "tp": tp, "period": period, "P_hi": P_hi, "P_lo": P_lo, "regen": regen}

def profile(d, t):
    ph = t % d["period"]
    if ph < d["tp"]:
        return d["P_hi"]
    if d["regen"] > 0 and ph >= d["period"] - d["tp"]:
        return -d["regen"]*d["P_avg"]
    return d["P_lo"]

class Batt:
    def __init__(self, cell, n, hA_scale=1.0):
        self.cell = cell; self.n = n
        self.R = cell["R_ohm"]*NS_B/n     # n parallel strings of NS_B cells on the 48 V bus
        self.Q = cell["Ah"]*n
        self.soc = 0.8
        self.mass = cell["mass_kg"]*n*NS_B*PACK_FACTOR
        self.T = T_AMB
        self.hA = HA_PC*n*NS_B*hA_scale*(cell["mass_kg"]/PC["mass_kg"])**0.67
        self.Cth = CP*cell["mass_kg"]*n*NS_B
        self.heat_J = 0.0
    def ocv(self):
        return NS_B*ocv_lfp(self.soc)
    def step(self, I, dt):
        # I > 0 discharge
        self.soc -= I*dt/3600.0/self.Q
        q = I*I*self.R
        self.heat_J += q*dt
        self.T += (q - self.hA*(self.T - T_AMB))*dt/self.Cth
        return self.ocv() - I*self.R

VBUS = 48.0
NS_B = 15          # LFP cells in series for a 48 V bus
NS_C = 18          # 2.7 V supercapacitors in series for a 48 V bus

class Cap:
    """Supercapacitor bank on the 48 V bus: np parallel strings of NS_C cells."""
    def __init__(self, n, v_rated_cells=1):
        self.n = n
        self.C = SC["C_F"]*n/NS_C
        self.ESR = SC["ESR_ohm"]*NS_C/n
        self.V = VBUS*0.95
        self.mass = SC["mass_kg"]*n*NS_C*1.2
        self.T = T_AMB
        self.hA = 0.5*n*NS_C
        self.Cth = 900*SC["mass_kg"]*n*NS_C
        self.heat_J = 0.0
    def step(self, I, dt):
        self.V -= I*dt/self.C
        q = I*I*self.ESR
        self.heat_J += q*dt
        self.T += (q - self.hA*(self.T - T_AMB))*dt/self.Cth
        return self.V - I*self.ESR

def simulate(kind, d, n_b, n_c, cell=PC, hours=1.0, dt=None, i_share_ctrl=True):
    """kind: battery, passive, one_conv, two_conv. Bus voltage = cell voltage level
    (parallel strings). Returns metrics."""
    dt = dt or min(0.1, d["tp"]/10)
    b = Batt(cell, n_b)
    c = Cap(n_c) if n_c > 0 else None
    t = 0.0
    T_end = hours*3600
    E_load = 0.0; E_loss_conv = 0.0
    Ib_hist = []; Tb = []; Tc = []
    Vbus_min = 99; fail = False
    # converter rating
    while t < T_end:
        P = profile(d, t)
        Vb_oc = b.ocv()
        if kind == "battery" or c is None:
            I = P/max(Vb_oc, 0.5)
            # solve I from (Voc - IR) I = P
            disc = Vb_oc**2 - 4*b.R*P
            if disc < 0:
                fail = True; break
            I = (Vb_oc - math.sqrt(disc))/(2*b.R) if P >= 0 else (Vb_oc - math.sqrt(Vb_oc**2 - 4*b.R*P))/(2*b.R)
            V = b.step(I, dt)
            Ib = I
        elif kind == "passive":
            # both on same bus. Solve bus voltage.
            Vc_oc = c.V
            # currents: Ib = (Vb_oc - V)/Rb, Ic = (Vc - V)/ESR, (Ib+Ic) V = P
            Rb = b.R; Rc = c.ESR
            # V^2 (1/Rb + 1/Rc) - V (Vb/Rb + Vc/Rc) + P = 0
            A = 1/Rb + 1/Rc
            B = -(Vb_oc/Rb + Vc_oc/Rc)
            Cc = P
            disc = B*B - 4*A*Cc
            if disc < 0:
                fail = True; break
            V = (-B + math.sqrt(disc))/(2*A)
            Ib = (Vb_oc - V)/Rb
            Ic = (Vc_oc - V)/Rc
            b.step(Ib, dt); c.step(Ic, dt)
        elif kind in ("one_conv", "two_conv"):
            # battery supplies average power (plus cap refill), capacitor supplies the rest through converter
            P_b_target = d["P_avg"]
            # capacitor energy management: keep capacitor charged toward 95 percent between pulses
            Vtop = VBUS*0.95
            if c.V < Vtop and P < d["P_hi"]*0.99:
                deficit = 0.5*c.C*(Vtop**2 - c.V**2)          # J
                t_rest = max(d["period"] - d["tp"], 0.1)
                P_b_target = d["P_avg"] + deficit/t_rest/ETA_C
            P_b = P_b_target if P > 0 else P   # battery holds its target; surplus refills the capacitor
            if kind == "two_conv":
                P_b_bus = P_b*ETA_C if P_b > 0 else P_b/ETA_C
            else:
                P_b_bus = P_b
            P_c_bus = P - P_b_bus
            P_c = P_c_bus/ETA_C if P_c_bus > 0 else P_c_bus*ETA_C
            E_loss_conv += (abs(P_c - P_c_bus) + (abs(P_b_bus - P_b) if kind == "two_conv" else 0))*dt
            disc = Vb_oc**2 - 4*b.R*P_b
            if disc < 0:
                fail = True; break
            Ib = (Vb_oc - math.sqrt(disc))/(2*b.R)
            b.step(Ib, dt)
            Vc_oc = c.V
            disc = Vc_oc**2 - 4*c.ESR*P_c
            if disc < 0:
                fail = True; break
            Ic = (Vc_oc - math.sqrt(disc))/(2*c.ESR)
            c.step(Ic, dt)
            V = Vb_oc - Ib*b.R
            # capacitor voltage window: usable down to half
            if c.V < VBUS*0.5:
                fail = True; break
        if V < Vbus_min: Vbus_min = V
        if b.soc < 0.05:
            fail = True; break
        E_load += P*dt
        Ib_hist.append(Ib); Tb.append(b.T)
        if c is not None: Tc.append(c.T)
        t += dt
    if fail:
        return {"fail": True}
    Ib_hist = np.array(Ib_hist)
    mass = b.mass + (c.mass if c is not None else 0)
    if kind in ("one_conv", "two_conv"):
        mass += CONV_KG_KW*max(d["P_hi"] - d["P_avg"], 0)/1000
    if kind == "two_conv":
        mass += CONV_KG_KW*d["P_avg"]/1000
    Tmax_b = max(Tb)
    # life factor from mean battery temperature rise
    Tmean_b = float(np.mean(Tb))
    life_rel = FADE**(-(Tmean_b - T_AMB)/10.0)
    return {"fail": False, "mass_kg": mass, "batt_mass_kg": b.mass, "cap_mass_kg": c.mass if c is not None else 0,
            "Ib_peak": float(Ib_hist.max()), "Ib_rms": float(np.sqrt(np.mean(Ib_hist**2))),
            "batt_heat_Wh": b.heat_J/3600, "cap_heat_Wh": c.heat_J/3600 if c is not None else 0,
            "conv_loss_Wh": E_loss_conv/3600, "E_load_Wh": E_load/3600,
            "T_batt_max_C": Tmax_b, "T_batt_mean_C": Tmean_b, "T_cap_max_C": max(Tc) if Tc else None,
            "life_rel_vs_25C": life_rel, "soc_end": b.soc, "Vbus_min": Vbus_min,
            "cap_V_end": c.V if c is not None else None}

def min_size(kind, d, cell=PC, hours=1.0, nb_max=4000):
    """Smallest battery count (and capacitor count for hybrids) that survives the duty
    with battery current within pulse rating and temperatures within limits."""
    best = None
    nb_list = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048]
    nc_options = [0] if kind == "battery" else [1, 2, 4, 8, 16]
    for nb in nb_list:
        for nc in nc_options:
            r = simulate(kind, d, nb, nc, cell, hours)
            if r["fail"]:
                continue
            I_cell_peak = r["Ib_peak"]/nb
            if I_cell_peak > cell.get("I_pulse_A", cell["I_cont_A"]*2):
                continue
            if r["T_batt_max_C"] > 60:
                continue
            if best is None or r["mass_kg"] < best["mass_kg"]:
                best = dict(r, n_b=nb, n_c=nc)
        if best is not None and kind == "battery":
            break
        if best is not None and nb > best["n_b"]*1.5:
            break
    return best

def run():
    res = {}
    P_avg = 1000.0  # W, 1 kW average as in the filed mode map
    duties = []
    for r in [3, 10]:
        for tp in [1.0, 10.0, 60.0]:
            duties.append(duty(P_avg, r, tp))
    rows = []
    for d in duties:
        row = {"r": d["r"], "tp": d["tp"], "P_avg_W": P_avg}
        for kind, cell, label in [("battery", PC, "power_lfp_alone"), ("battery", EC, "energy_lfp_alone"),
                                  ("passive", PC, "passive_parallel"), ("one_conv", PC, "one_converter"),
                                  ("two_conv", PC, "two_converters")]:
            m = min_size(kind, d, cell)
            if m is None:
                row[label] = None
            else:
                row[label] = {k: m[k] for k in ["mass_kg", "n_b", "n_c", "Ib_peak", "batt_heat_Wh", "cap_heat_Wh",
                                                 "conv_loss_Wh", "T_batt_max_C", "T_batt_mean_C", "life_rel_vs_25C"]}
        rows.append(row)
    res["duty_sweep"] = rows

    # stationary case: mass matters less; compare losses and heat for a large store
    stat = []
    for r, tp in [(5, 10.0)]:
        d = duty(100e3, r, tp)  # 100 kW average
        row = {"r": r, "tp": tp}
        for kind, label in [("battery", "power_lfp_alone"), ("passive", "passive_parallel"), ("one_conv", "one_converter")]:
            m = min_size(kind, d, PC, hours=0.5, nb_max=200000)
            row[label] = None if m is None else {k: m[k] for k in ["mass_kg", "batt_heat_Wh", "cap_heat_Wh", "conv_loss_Wh", "T_batt_max_C", "life_rel_vs_25C", "E_load_Wh"]}
        stat.append(row)
    res["stationary"] = stat

    # regen capture: capacitor can take regen pulses
    regen = []
    for rr in [2.0]:
        d = duty(P_avg, 3, 1.0, regen=rr)
        row = {"regen_ratio": rr}
        for kind, label in [("battery", "power_lfp_alone"), ("one_conv", "one_converter")]:
            m = min_size(kind, d, PC)
            row[label] = None if m is None else {"mass_kg": m["mass_kg"], "T_batt_max_C": m["T_batt_max_C"]}
        regen.append(row)
    res["regen"] = regen
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    return res

if __name__ == "__main__":
    r = run()
    for row in r["duty_sweep"]:
        s = "r=%s tp=%s" % (row["r"], row["tp"])
        for k in ["power_lfp_alone", "energy_lfp_alone", "passive_parallel", "one_converter", "two_converters"]:
            m = row[k]
            s += " | %s: " % k + ("none" if m is None else "%.2f kg T%.1f life %.2f" % (m["mass_kg"], m["T_batt_max_C"], m["life_rel_vs_25C"]))
        print(s)
    print("stationary")
    for row in r["stationary"]:
        print(json.dumps(row))
    print("regen", r["regen"])
