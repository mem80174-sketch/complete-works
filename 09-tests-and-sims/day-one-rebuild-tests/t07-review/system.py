import json, math, copy
from plants import *
import plants

MJ = BBL_KG/1000.0   # kJ/kg -> MJ/bbl
BPD = 150000
GAS = 4.0/1.055056/1000   # $/MJ
ELEC = 80.0/3600          # $/MJ
ETA_F = 0.88; ETA_E = 0.98
DTP = 40.0                # practical approach, K
OUT = {}

FILED = [(177, 350*MM), (204, 350*MM), (343, 350*MM), (455, 30*MM), (565, 30*MM)]
# sketch reading: base partitioned under four chambers, pressure falling along the base
SKETCH = [(177, 500*MM), (204, 350*MM), (343, 200*MM), (455, 40*MM), (565, 20*MM)]

def tot(pl, dT=DTP):
    s = summary(pl, dT); return s['net'] + s['steam'] + s['vac']

def best_cascade(name, light, heavy, **kw):
    """Grid search over a light-zone and a heavy-zone pressure; same grid for every cascade."""
    best = None
    for L in light:
        for H in heavy:
            if H > L: continue
            st = [(177, L), (204, L), (343, L), (455, H), (565, H)]
            pl = cascade(name, st, **kw); sm = summary(pl, DTP); v = sm['net']+sm['steam'] + sm['vac']*(ELEC/GAS)*ETA_F
            if best is None or v < best[0]: best = (v, pl, st)
    pl = best[1]; pl.info['steps'] = [(c, round(P/MM)) for c, P in best[2]]; pl.steps = best[2]
    return pl

LIGHT = [1.5*ATM, 1.0*ATM, 500*MM, 350*MM, 250*MM, 200*MM, 150*MM, 100*MM, 70*MM]
HEAVY = [80*MM, 40*MM, 30*MM, 20*MM, 15*MM]

def naphtha_routes(steps, **kw):
    """Naphtha as the reflux fluid. Each chamber needs the same reflux duty for equal purity.
    Returns naphtha circulated and the extra heat each routing adds."""
    base = cascade("n", steps, **kw)
    nm = W0*MASK['naphtha']; nm = nm/nm.sum(); Ln = latent(nm)
    f = W0.copy(); need = []
    for (c, P), sc in zip(steps, base.info['secs']):
        l, f = split(f, c, kw.get('width', WIDTH))
        need.append((sc['reflux']*latent(l)/l.sum(), sc['top_C']+273.15, P))
    mass = lambda q, Td, Tin: q/(Ln + CP*max(Td-Tin, 0))
    direct = [mass(q, Td, TOUT) for q, Td, P in need]
    # diagonal: liquid naphtha moves tooth to tooth and arrives warmer
    Tin = TOUT; diag = []
    for q, Td, P in need:
        diag.append(mass(q, Td, Tin)); Tin = max(Tin, min(Td, Tin + 30))
    return dict(direct=sum(direct), diagonal=sum(diag), per_chamber=direct)

def naphtha_strip(steps, slip=0.1, **kw):
    """Naphtha slip into the hottest chamber lowers hydrocarbon partial pressure there,
    replacing part of the stripping steam. The naphtha is vaporized and recovered."""
    pl = cascade("slip", steps, **kw)
    c, P = steps[-1]
    f = W0.copy()
    for cc, _ in steps[:-1]: _, f = split(f, cc, kw.get('width', WIDTH))
    l, h = split(f, c, kw.get('width', WIDTH))
    nm = W0*MASK['naphtha']; nm = nm/nm.sum()
    m = slip*FRAC['naphtha']
    n_n = (nm*m/MW).sum(); n_l = (l/MW).sum()
    y = n_l/(n_l+n_n)
    T_plain = bubble(h, P); T_slip = bubble(h, P*y)
    q = latent(nm*m) + m*CP*(T_slip-TOUT)
    return dict(slip_kg=m, y_hc=y, T_plain_C=T_plain-273.15, T_slip_C=T_slip-273.15, q_kJ=q/1e3, m=nm*m, T=T_slip, P=P)

def with_slip(steps, slip, **kw):
    s = naphtha_strip(steps, slip, **kw)
    pl = cascade("slip", steps[:-1], **kw)
    # rebuild full with modified last section
    pl = Plant("slip"); f = W0.copy(); T = T0; secs = []
    for c, P in steps[:-1]:
        _, f, T, sc = section(pl, f, c, P, T, overflash=0.03, **kw); secs.append(sc)
    c, P = steps[-1]
    _, f, T, sc = section(pl, f, c, P*s['y_hc'], T, overflash=0.03, **kw); secs.append(sc)
    pl.cool_out(f, T)
    m = s['m']; Td, Tc = cond_range(m, P)
    pl.elec += vac_load(m, P)
    pl.heat(m, TOUT, T); pl.boil(latent(m), T)
    pl.heat(m, T, Tc); pl.cond(latent(m), Td, Tc); pl.cool_out(m, Tc)
    pl.info = dict(Tmax_C=max(x['bottom_C'] for x in secs), secs=secs)
    return pl, s

# ---------------- FCC ----------------
def fcc(feed_frac, ccr, metals, resid_share):
    """FCC heat at temperature per kg crude. feed_frac kg FCC feed per kg crude."""
    coke = 0.045 + 0.75*ccr
    burn = coke*39.0e6
    flue = coke*14.5
    q_flue = flue*1150*(700-200)
    q_slurry = 0.30e6     # slurry pumparound 350 -> 250 C, assumed, checked against DOE
    q_cooler = max(coke-0.055, 0)*39.0e6*0.8   # catalyst cooler removes excess coke heat
    streams = [(973.15, 473.15, q_flue*feed_frac), (623.15, 523.15, q_slurry*feed_frac)]
    if q_cooler > 0: streams.append((973.15, 873.15, q_cooler*feed_frac))
    gross = (q_flue+q_slurry+q_cooler)/1e3
    # FCC's own fuel demand is served first from these streams
    keep = max(gross - kbtu(62), 0)/gross
    streams = [(a, b, q*keep) for a, b, q in streams]
    util = kbtu(62)*feed_frac; elec = kbtu(13)*feed_frac
    return dict(feed=feed_frac, ccr=ccr, metals=metals, coke=coke, gross_per_feed=gross, streams=streams,
                gross=gross*feed_frac, net=gross*keep*feed_frac, fuel_in=util, elec_in=elec, rfcc_ok=(ccr <= 0.09 and metals <= 50))

def integrate(pl, extra_hot=(), dT=DTP):
    H, C = pinch(pl.cold, list(pl.hot)+list(extra_hot), dT)
    return H/1e3, C/1e3

def coker(frac, Tin=370.0):
    """Thermal coking of vacuum residue: heat to 495 C, vaporize 75%, endothermic cracking."""
    return frac*(CP*(495-Tin) + 0.75*250e3 + 250e3)/1e3

def energy_cost(fuel_MJ, elec_MJ, e=ELEC):
    return fuel_MJ*GAS + elec_MJ*e

# ---------------- shared parts ----------------
def brine(salt_ptb=50, wash=0.05, recycle=0.96, metals_ppm=30, front=0.24):
    water = wash*0.159/BBL_KG*1000   # kg water per kg crude
    salt = salt_ptb*0.4536/1000/BBL_KG
    # concentrate brine by mechanical vapor recompression, 20 kWh/m3, and dry salt
    mvr = water*recycle*20*3.6   # kJ/kg crude
    dry = salt*0.1*2.3e3
    return dict(water_kg_bbl=water*BBL_KG, fresh_saved_kg_bbl=water*recycle*BBL_KG, salt_kg_bbl=salt*BBL_KG,
                elec_MJ_bbl=(mvr)*MJ, dry_MJ_bbl=dry*MJ, metals_front_g_bbl=metals_ppm*front*BBL_KG/1000)

def acid_loop(sulfur=0.015, captured=0.05):
    """Sulfur released as H2S in distillation and FCC off-gas; converted to H2SO4."""
    s = sulfur*captured
    h2so4 = s*98/32
    heat = s*(500e3/0.032)/1e3  # ~500 kJ/mol S to H2SO4
    return dict(s_kg_bbl=s*BBL_KG, h2so4_kg_bbl=h2so4*BBL_KG, heat_MJ_bbl=heat*MJ)

def nanofilter(fcc_feed, ccr):
    coke = 0.045+0.75*ccr
    flue_kg_s = fcc_feed*coke*14.5*BPD*BBL_KG/86400
    # hot gas filter: face velocity 1.5 m/min, 3 kPa drop, fan 70%
    vol = flue_kg_s/0.7
    area = vol/(1.5/60)
    fan = vol*3000/0.7/1e6
    # leach liquor filter
    liq_m3_d = 200.0
    area_l = liq_m3_d*1000/24/80
    return dict(gas_area_m2=area, fan_MW=fan, fan_MJ_bbl=fan*86400/BPD, liq_area_m2=area_l,
                capex_liq_M=area_l*1500/1e6, capex_gas_M=area*1500/1e6)

def byproducts(fcc_feed, metals_ppm=30, capture=0.75):
    t_yr = BPD*BBL_KG*350/1000
    decant = fcc_feed*0.06*t_yr
    needle = decant*0.8*0.30
    V = metals_ppm*0.7e-6*t_yr*capture*1.785
    Ni = metals_ppm*0.3e-6*t_yr*capture*4.48
    ecat = fcc_feed*t_yr*0.0008
    reo = ecat*0.02*0.8
    # values $/t, public-order assumptions
    val = needle*(1500-400/0.3) + V*10000 + Ni*4000 + reo*1500
    return dict(decant_t=decant, needle_t=needle, V2O5_t=V, NiSO4_t=Ni, REO_t=reo, gross_usd_bbl=val/(BPD*350),
                needle_usd_bbl=needle*(1500-400/0.3)/(BPD*350), metals_usd_bbl=(V*10000+Ni*4000+reo*1500)/(BPD*350))

def vessel_factor(pl):
    """Vapor volume relative index: sum over sections of vapor moles * T / P."""
    v = 0.0
    for s in pl.info['secs']:
        P = s.get('P_mmHg', 760)*MM
        v += (s['top_C']+273.15)/P
    return v
