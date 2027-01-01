"""Shared storage model for the heat-activated split cells, the hybrid battery and
capacitor store, and the super-battery. Public NASA7 gas data (t03 copy) for gas
thermodynamics; condensed-phase data from standard tables (see inputs)."""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = 8.314462618
F = 96485.332
SIG = 5.6704e-8
G0 = 9.80665
NASA = json.load(open(os.path.join(HERE, "nasa7_public.json")))

def hs(name, T):
    t = NASA[name]["t"]; dd = NASA[name]["d"]
    a = dd[0] if T <= t[1] else dd[-1]
    a1, a2, a3, a4, a5, a6, a7 = a
    h = (a1 + a2*T/2 + a3*T**2/3 + a4*T**3/4 + a5*T**4/5)*T + a6
    s = a1*math.log(T) + a2*T + a3*T**2/2 + a4*T**3/3 + a5*T**4/4 + a7
    return h*R, s*R

def rxn(T, stoich):
    """stoich: dict species -> coefficient (products positive). Returns dH, dG per mol reaction."""
    dH = sum(v*hs(k, T)[0] for k, v in stoich.items())
    dS = sum(v*hs(k, T)[1] for k, v in stoich.items())
    return dH, dH - T*dS

def water(T):
    """H2 + 1/2 O2 -> H2O(g)."""
    return rxn(T, {"H2O": 1, "H2": -1, "O2": -0.5})

# ---------------- condensed phases: Hf298 (J/mol), S298 (J/molK), Cp(T)=a+bT+c/T^2 ----------------
COND = {
    "Fe":    (-0.0,     27.28, (14.95, 28.08e-3, 1.55e5)),     # alpha-Fe, 298-800 K; gamma above
    "Fe_g":  (-0.0,     27.28, (24.48, 8.45e-3, 0.0)),
    "FeO":   (-272000., 60.75, (50.80, 8.61e-3, -3.31e5)),     # wustite (approx Fe0.947O)
    "Fe3O4": (-1118400., 146.4, (91.55, 201.7e-3, 0.0)),
    "Al":    (-0.0,     28.30, (20.67, 12.38e-3, 0.0)),
    "Al2O3": (-1675700., 50.92, (106.6, 17.78e-3, -28.53e5)),
    "AlOH3": (-1293300., 68.44, (72.26, 90.0e-3, -12.0e5)),    # gibbsite, Cp approx
    "H2Ol":  (-285830., 69.91, (75.3, 0.0, 0.0)),
}
T_FE_TRANSITION = 800.0 + 273.15  # rough; alpha data used below 1185 K, gamma above

def cond(name, T):
    if name == "Fe" and T > 1185.0:
        name = "Fe_g"
    Hf, S0, (a, b, c) = COND[name]
    T0 = 298.15
    dH = a*(T-T0) + b/2*(T**2-T0**2) - c*(1/T - 1/T0)
    dS = a*math.log(T/T0) + b*(T-T0) - c/2*(1/T**2 - 1/T0**2)
    return Hf + dH, S0 + dS

def cond_rxn(T, stoich_c, stoich_g):
    dH = sum(v*cond(k, T)[0] for k, v in stoich_c.items()) + sum(v*hs(k, T)[0] for k, v in stoich_g.items())
    dS = sum(v*cond(k, T)[1] for k, v in stoich_c.items()) + sum(v*hs(k, T)[1] for k, v in stoich_g.items())
    return dH, dH - T*dS

def feo_oxidation(T):
    """Fe + 1/2 O2 -> FeO (wustite)."""
    return cond_rxn(T, {"FeO": 1, "Fe": -1}, {"O2": -0.5})

def fe3o4_oxidation(T):
    """3 Fe + 2 O2 -> Fe3O4, per mol O (divide by 2)."""
    dH, dG = cond_rxn(T, {"Fe3O4": 1, "Fe": -3}, {"O2": -2})
    return dH/4, dG/4

def al_oxidation(T):
    """2 Al + 3/2 O2 -> Al2O3, per mol Al."""
    dH, dG = cond_rxn(T, {"Al2O3": 1, "Al": -2}, {"O2": -1.5})
    return dH/2, dG/2

def al_air_aqueous(T=298.15):
    """Al + 3 H2O(l) -> Al(OH)3 + 3/2 H2, per mol Al. Returns dH, dG."""
    return cond_rxn(T, {"AlOH3": 1, "Al": -1, "H2Ol": -3}, {"H2": 1.5})

# ---------------- split cell electrochemistry ----------------
def split_cell_thermo(Tc, pair="FeO"):
    T = Tc + 273.15
    dH, dG = feo_oxidation(T) if pair == "FeO" else fe3o4_oxidation(T)
    n = 2.0  # electrons per O atom
    return {"E_rev": -dG/(n*F), "E_tn": -dH/(n*F), "dH": dH, "dG": dG,
            "heat_share_ceiling": (dH-dG)/dH}

def asr(Tc, asr_ref, T_ref=800.0, Ea_eV=0.8):
    """Area specific resistance, Arrhenius around a reference point."""
    T = Tc + 273.15; Tr = T_ref + 273.15
    k = 8.617333e-5
    return asr_ref*math.exp(Ea_eV/k*(1/T - 1/Tr))

def split_cell_cycle(Tc, j_Acm2, asr_ref, t_dis_h, t_chg_h, util=0.5, e_fe_full_Whkg=1000.0,
                     idle_h=0.0, heater_share=0.0, aux_frac=0.03, conv=0.97, pair="FeO",
                     T_ref=800.0, Ea_eV=0.8):
    """One discharge/charge cycle of a sealed metal/metal-oxide split cell.
    j in A/cm2. asr_ref is the area specific resistance at T_ref."""
    th = split_cell_thermo(Tc, pair)
    Ra = asr(Tc, asr_ref, T_ref, Ea_eV)
    eta = Ra*j_Acm2
    Vd = th["E_rev"] - eta
    Vc = th["E_rev"] + eta
    if Vd <= 0.05:
        return None
    q = j_Acm2*t_dis_h          # Ah/cm2 discharged (charge uses same charge over t_chg_h)
    jc = q/t_chg_h
    eta_c = Ra*jc
    Vc = th["E_rev"] + eta_c
    E_out = Vd*q*conv
    E_in = Vc*q/conv
    # heat: discharge releases E_tn*q - Vd*q ; charge absorbs E_tn*q - Vc*q
    heat_dis = (th["E_tn"] - Vd)*q
    heat_chg_absorbed = (th["E_tn"] - Vc)*q   # positive = cell takes heat in
    return {"E_rev": th["E_rev"], "E_tn": th["E_tn"], "asr": Ra, "Vd": Vd, "Vc": Vc,
            "q_Ahcm2": q, "E_out": E_out, "E_in": E_in, "rte_elec": E_out/E_in,
            "heat_dis": heat_dis, "heat_chg_absorbed": heat_chg_absorbed,
            "heat_share_ceiling": th["heat_share_ceiling"]}

# ---------------- heat loss of a hot stack ----------------
def box_area_volume(V, aspect=2.0):
    """Box of volume V with sides a, a, aspect*a. Returns outer area."""
    a = (V/aspect)**(1/3)
    b = aspect*a
    return 2*a*a + 4*a*b

def heat_loss_W(T_hot_C, T_amb_C, area_m2, ins_m, k_ins=0.035, emis=0.8, h_conv=5.0, extra_W=0.0):
    """Insulated box: conduction through insulation in series with outer surface loss."""
    Th = T_hot_C + 273.15; Ta = T_amb_C + 273.15
    R_ins = ins_m/k_ins
    # iterate outer surface temperature
    Ts = Ta + 5
    for _ in range(50):
        h_rad = emis*SIG*(Ts**2 + Ta**2)*(Ts + Ta)
        q = (Th - Ts)/R_ins
        Ts_new = Ta + q/(h_rad + h_conv)
        if abs(Ts_new - Ts) < 1e-6:
            Ts = Ts_new; break
        Ts = Ts_new
    return q*area_m2 + extra_W, Ts - 273.15

# ---------------- exhaust gas ----------------
def flue_cp(T):
    """Approx exhaust cp J/kgK (combustion products with N2)."""
    h1, _ = hs("N2", T); 
    return 1150.0 + 0.15*(T - 300.0)

def exhaust_heat_kW(mdot, T_in_C, T_out_C):
    Tm = 0.5*(T_in_C + T_out_C) + 273.15
    return mdot*flue_cp(Tm)*(T_in_C - T_out_C)/1000

# ---------------- thermoelectric ----------------
def teg_efficiency(Th_C, Tc_C, ZT):
    Th = Th_C + 273.15; Tc = Tc_C + 273.15
    Tm = 0.5*(Th + Tc)
    M = math.sqrt(1 + ZT)
    return (Th - Tc)/Th*(M - 1)/(M + Tc/Th)

# ---------------- ORC ----------------
def orc_efficiency(T_src_in_C, T_src_out_C, T_cond_C=40.0, eta_2nd=0.5, pinch=15.0):
    """Heat-to-electric efficiency of an ORC on a gas stream. Uses the Lorenz
    (mean thermodynamic) temperature of the source as the hot reservoir."""
    T1 = T_src_in_C + 273.15; T2 = T_src_out_C + 273.15
    T_lor = (T1 - T2)/math.log(T1/T2) - pinch
    Tc = T_cond_C + 273.15
    if T_lor <= Tc:
        return 0.0
    return eta_2nd*(1 - Tc/T_lor)
