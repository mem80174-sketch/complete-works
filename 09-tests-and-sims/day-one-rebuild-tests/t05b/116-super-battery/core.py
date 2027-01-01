"""Super-battery (dossier 116) shared physics. t05b."""
import math, json, os
F = 96485.0
MW = dict(Al=26.98, S=32.06, O2=32.0, H2O=18.02, H2=2.016, NaOH=40.0, AlOH3=78.0, Al2O3=101.96,
          AlCl3=133.34, NaCl=58.44, KCl=74.55, Cl2=70.9, C2H5OH=46.07, NH3=17.03, C2H4=28.05)

# ---------- Pang 2022 Nature Extended Data Table 1 pouch reconstruction ----------
def pouch(pe_load, pe_n, am_frac, cap, V, ne_load, ne_n, elec, pe_cc_um=12, pe_cc_rho=2.7,
          ne_cc_um=0, ne_cc_rho=8.96, sep_um=20, sep_por=0.5, sep_rho=2.5):
    A_pe = 4.5*6.5; A_ne = 4.7*6.7
    pe = pe_load*1e-3*A_pe*pe_n
    am = pe*am_frac
    ne = ne_load*1e-3*A_ne*ne_n
    pe_cc = (pe_n/2)*A_pe*pe_cc_um*1e-4*pe_cc_rho
    ne_cc = math.ceil(ne_n/2)*A_ne*ne_cc_um*1e-4*ne_cc_rho
    sep = pe_n*A_ne*sep_um*1e-4*sep_rho*(1-sep_por)
    # packaging film 21.8 mg/cm2, two faces plus 5 mm margin
    film = 2*(5.0+1.0)*(7.0+1.0)*21.8e-3
    tabs = 0.5
    mass = pe+ne+elec+pe_cc+ne_cc+sep+film+tabs
    Ah = am*cap/1000
    Wh = Ah*V
    return dict(mass_g=mass, Ah=Ah, Wh=Wh, Whkg=Wh/mass*1000, am_g=am, ne_g=ne, elec_g=elec,
                parts=dict(pe=pe, ne=ne, elec=elec, pe_cc=pe_cc, ne_cc=ne_cc, sep=sep, film=film, tabs=tabs))

def als_cell(cap=1200.0, V=1.08, elec=10.3):
    return pouch(10, 34, 0.75, cap, V, 3.6, 35, elec)

def lfp_ref():
    return pouch(25, 26, 0.96, 145, 3.3, 11.0, 27, 6.6, ne_cc_um=8, sep_um=16, sep_por=0.45, sep_rho=0.92)

def nmc_ref():
    return pouch(22, 24, 0.95, 180, 3.8, 11.8, 25, 6.8, ne_cc_um=8, sep_um=16, sep_por=0.45, sep_rho=0.92)

# Pang discharge rate data, mAh/g S. 1D defined on 1675 mAh/g (100C = 335 A/g? 200C=335 A/g -> 1C=1.675 A/g)
RATE = [(0.2, 1350.0), (2.0, 670.0), (20.0, 360.0)]
def rate_cap(D):
    D = max(D, 0.05)
    pts = RATE
    if D <= pts[0][0]: return pts[0][1]
    for (a, ca), (b, cb) in zip(pts, pts[1:]):
        if D <= b:
            t = math.log(D/a)/math.log(b/a); return ca+(cb-ca)*t
    a, ca = pts[-2]; b, cb = pts[-1]
    return max(100.0, cb + (cb-ca)/math.log(b/a)*math.log(D/b))

# ---------- thermal ----------
def bay(vol_m3, t_ins, k=0.0195, rho=170.0, T_in=105.0, T_out=20.0, bridge=1.3, aspect=(2.0, 1.5, 0.4)):
    s = (vol_m3/(aspect[0]*aspect[1]*aspect[2]))**(1/3)
    L, W, H = [a*s for a in aspect]
    A = 2*(L*W+L*H+W*H)
    # mid-plane area
    Am = 2*((L+t_ins)*(W+t_ins)+(L+t_ins)*(H+t_ins)+(W+t_ins)*(H+t_ins))
    Q = bridge*k*Am*(T_in-T_out)/t_ins
    return dict(area=Am, loss_W=Q, ins_kg=Am*t_ins*rho)

# ---------- aluminum air ----------
def alair(E_kWh, P_kW, V=1.3, util=0.85, water_ratio=1.0, elec_ratio=0.5, hw_kg_kW=3.0,
          case_frac=0.10, o2=False, smelt=14.0, calc=3.2):
    Ah_kg = 3*F/MW['Al']/3.6   # Ah per kg
    kWh_kgAl = Ah_kg*V*util/1000
    Al = E_kWh/kWh_kgAl
    # water consumed: 1.5 mol H2O per mol Al -> Al(OH)3 ; corrosion 3 mol
    w_cons = (util*1.5 + (1-util)*3.0)*MW['H2O']/MW['Al']
    water = Al*max(water_ratio, w_cons)
    elec = Al*elec_ratio
    hw = P_kW*hw_kg_kW
    O2 = Al*util*0.75*MW['O2']/MW['Al'] if o2 else 0.0
    core = Al+water+elec+hw+O2
    mass = core*(1+case_frac)
    H2 = Al*(1-util)*1.5*MW['H2']/MW['Al']
    alumina = Al*MW['Al2O3']/(2*MW['Al'])
    recycle = Al*smelt + alumina*calc/3.6
    return dict(Al_kg=Al, water_kg=water, elec_kg=elec, hw_kg=hw, O2_kg=O2, mass_kg=mass,
                Whkg=E_kWh*1000/mass, kWh_kgAl=kWh_kgAl, H2_kg=H2, recycle_kWh=recycle,
                rte=E_kWh/recycle, w_cons=w_cons)

FUELS = {
 'ethanol': dict(LHV=26.8/3.6, tank=0.08, usd_kg=1.57/(3.785*0.789), o2=3*32.0/46.07, eff=0.52),
 'ammonia': dict(LHV=18.6/3.6, tank=0.25, usd_kg=960.83/907.2, o2=0.75*32.0/17.03, eff=0.51),
 'ethylene': dict(LHV=47.2/3.6, tank=1.2, usd_kg=1.57/(3.785*0.789)/(28.05/46.07)*1.1, o2=3*32.0/28.05, eff=0.50),
 'jet': dict(LHV=43.0/3.6, tank=0.08, usd_kg=1.57/(3.785*0.789)/0.56*1.3, o2=3.4, eff=0.45),
 'hydrogen': dict(LHV=120.0/3.6, tank=15.0, usd_kg=5.0, o2=0.5*32.0/2.016, eff=0.55),
 'methanol': dict(LHV=19.9/3.6, tank=0.08, usd_kg=0.40, o2=1.5*32.0/32.04, eff=0.52),
 'diesel': dict(LHV=42.8/3.6, tank=0.08, usd_kg=4.91/(3.785*0.84), o2=3.4, eff=0.40),
}
