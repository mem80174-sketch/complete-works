"""Heat-activated split cells: thermodynamics, cell losses, hot-box heat balance."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))
NASA = json.load(open(os.path.join(H, "..", "common", "nasa7_public.json")))
Rg = 8.314462618; F = 96485.332; SIG = 5.6704e-8

def hs(n, T):
    t = NASA[n]["t"]; dd = NASA[n]["d"]
    a1, a2, a3, a4, a5, a6, a7 = dd[0] if T <= t[1] else dd[-1]
    h = (a1 + a2*T/2 + a3*T**2/3 + a4*T**3/4 + a5*T**4/5)*T + a6
    s = a1*math.log(T) + a2*T + a3*T**2/2 + a4*T**3/3 + a5*T**4/4 + a7
    return h*Rg, s*Rg

# Condensed phases: Hf298 J/mol, S298 J/molK, mean Cp J/molK (NIST-JANAF / standard tables)
COND = {
 "Fe": (0.0, 27.3, 33.0), "Fe3O4": (-1118400.0, 146.4, 190.0), "FeO": (-272000.0, 60.8, 54.0),
 "Mo": (0.0, 28.7, 27.0), "MoO2": (-588900.0, 46.3, 70.0),
 "Ni": (0.0, 29.9, 31.0), "NiO": (-239700.0, 38.0, 52.0),
 "W": (0.0, 32.6, 26.0), "WO2": (-589700.0, 50.5, 70.0),
}
def cs(n, T):
    h0, s0, cp = COND[n]
    return h0 + cp*(T-298.15), s0 + cp*math.log(T/298.15)

def rxn(T, st):
    dH = dS = 0.0
    for k, v in st.items():
        h, s = (hs(k, T) if k in NASA else cs(k, T))
        dH += v*h; dS += v*s
    return dH, dH - T*dS

# per mole of O atoms transferred: (stoich, electrons, metal molar mass per O)
PAIRS = {
 "Fe/Fe3O4": ({"Fe3O4": 0.25, "Fe": -0.75, "O2": -0.5}, 2, 0.75*0.05585),
 "Fe/FeO": ({"FeO": 1, "Fe": -1, "O2": -0.5}, 2, 0.05585),
 "Mo/MoO2": ({"MoO2": 0.5, "Mo": -0.5, "O2": -0.5}, 2, 0.5*0.09595),
 "W/WO2": ({"WO2": 0.5, "W": -0.5, "O2": -0.5}, 2, 0.5*0.18384),
 "Ni/NiO": ({"NiO": 1, "Ni": -1, "O2": -0.5}, 2, 0.05869),
 "H2/H2O": ({"H2O": 1, "H2": -1, "O2": -0.5}, 2, 0.002016),
}
def thermo(pair, Tc, pO2=1.0):
    st, n, m = PAIRS[pair]; T = Tc+273.15
    dH, dG = rxn(T, st)
    dG -= 0.5*Rg*T*math.log(pO2)
    return dict(E=-dG/(n*F), Etn=-dH/(n*F), share=(dH-dG)/dH, Whkg_metal=-dG/3600/m)

# Cell resistance. ASR in ohm cm2.
# Proton ceramic: anchored so that at 600 C the Duan 2019 RePCEC point (75 percent at 0.84/0.14 A/cm2) is reproduced.
# Oxide ion: 0.25 ohm cm2 at 800 C (typical planar SOC).
def asr(kind, Tc, scale=1.0):
    k = 8.617e-5; T = Tc+273.15
    if kind == "oxide":
        # best of a zirconia cell (0.25 at 800 C) and a doped-ceria cell (0.5 at 650 C)
        ysz = 0.25*math.exp(0.9/k*(1/T-1/1073.15))
        gdc = 0.5*math.exp(0.7/k*(1/T-1/923.15))
        return scale*(min(ysz, gdc) if Tc <= 650 else min(ysz, 0.5))
    return scale*0.25*math.exp(0.6/k*(1/T-1/873.15))

# Redox-bed loss of metal/metal-oxide storage, calibrated to the published 550 C proton iron-air
# battery (82.9 percent at 0.2C, OSTI 2418255) and its 500 C point (61.8 percent).
def bed(pair, Tc):
    if pair == "H2/H2O": return 0.0
    k = 8.617e-5; T = Tc+273.15
    base = 0.35 if pair.startswith("Fe") else 1.5   # Mo published 61.7 percent at 550 C
    return base*math.exp(1.0/k*(1/T-1/823.15))

def cell(pair, kind, Tc, j, jc=None, pO2=1.0, scale=1.0, fe=1.0, bedscale=1.0):
    jc = j if jc is None else jc
    th = thermo(pair, Tc, pO2); R = asr(kind, Tc, scale) + bedscale*bed(pair, Tc)
    Vd = th["E"]-R*j; Vc = th["E"]+R*jc
    if Vd <= 0.05: return None
    if kind == "proton": fe = fe*0.95   # Duan 2019 faradaic efficiency 90 to 98 percent
    return dict(th, R=R, Vd=Vd, Vc=Vc, rte=Vd/Vc*fe, Wcm2=Vd*j,
                q_dis=(th["Etn"]-Vd)/Vd,          # heat released per J electric out
                q_chg=(th["Etn"]-Vc)/Vc)          # heat absorbed per J electric in

def box_loss(V, Tc, ins=0.1, k=0.03, Ta=25.0, bridge=0.2):
    """Heat loss of an insulated cube of volume V m3. Conduction through insulation, mean area."""
    a = V**(1/3)
    A = 6*(a+ins)**2
    return k*A*(Tc-Ta)/ins*(1+bridge)
