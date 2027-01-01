"""Fast analytic sizing of the hybrid battery and capacitor store.
All sizes are continuous cell counts, so no minimum bank size is imposed."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
from parts import BATT, FAST, P

def pulse_duty(name, Pavg, r, tp, hours=1.0, regen=0.0, base=0.0, per_day=1.0):
    """Repeating pulse of r*Pavg for tp seconds. base is the off-pulse level as a share of Pavg.
    regen is a returned pulse (share of Pavg) lasting tp right after the load pulse."""
    hi = r*Pavg; lo = base*Pavg; rg = regen*Pavg
    # period chosen so the mean equals Pavg
    E_fixed = hi*tp - rg*tp
    t_fixed = tp + (tp if regen else 0.0)
    rest = (E_fixed - Pavg*t_fixed)/(Pavg - lo)
    if rest < 0:
        raise ValueError(name)
    seg = [(tp, hi)]
    if regen: seg.append((tp, -rg))
    if rest > 1e-12: seg.append((rest, lo))
    return dict(name=name, seg=seg, hours=hours, per_day=per_day, r=r, tp=tp)

def seg_duty(name, seg, hours, per_day=1.0):
    T = sum(t for t, _ in seg); avg = sum(t*p for t, p in seg)/T
    pk = max(p for _, p in seg)
    tp = max(t for t, p in seg if p >= pk*0.999)
    return dict(name=name, seg=seg, hours=hours, per_day=per_day, r=pk/avg, tp=tp)

def stats(d):
    seg = d["seg"]; T = sum(t for t, _ in seg)
    avg = sum(t*p for t, p in seg)/T
    return T, avg

def life_cycles(b, dT, c_rms, p=P):
    """Throughput life in full cycles. Wang 2011 Arrhenius term plus a mild rate term."""
    T0 = 298.15; T = T0 + dT + (p["T_amb"]-25)
    fT = math.exp(p["Ea"]/8.314*(1/T - 1/T0))
    fC = (max(c_rms, 0.5)/1.0)**(-0.15) if c_rms > 1 else 1.0
    return b["cycles"]*fT*fC

def batt_eval(bk, n, seg, d, p=P):
    b = BATT[bk]
    T, avg = stats(d)
    loss = 0.0; i2 = 0.0
    for t, pw in seg:
        I = pw/(n*b["V"])
        loss += I*I*b["R"]*n*t; i2 += I*I*t
    loss /= T
    c_rms = math.sqrt(i2/T)/b["Ah"]
    dT = loss/(p["hA_per_kg"]*n*b["kg"])
    return loss, c_rms, dT

def size_batt(bk, seg, d, p=P, extra=1.0, rms_override=None):
    """Smallest cell count meeting energy, peak, rms and temperature limits."""
    b = BATT[bk]; T, avg = stats(d)
    E = avg*d["hours"]
    nE = E/(b["Wh"]*p["dod"])
    nP = 0.0
    for t, pw in seg:
        if pw > 0:
            lim = b["c_pulse"] if t <= 10.0 else b["c_cont"]
            nP = max(nP, pw/(b["V"]*b["Ah"]*lim))
        elif pw < 0:
            nP = max(nP, -pw/(b["V"]*b["Ah"]*b["c_chg"]))
    rms = math.sqrt(sum(t*pw*pw for t, pw in seg)/T) if rms_override is None else rms_override
    nR = rms/(b["V"]*b["Ah"]*b["c_cont"])
    # thermal: loss/n = rms^2 R/(n^2 V^2) ; dT = loss/(hA kg n)
    nT = math.sqrt(rms**2*b["R"]/(b["V"]**2*p["hA_per_kg"]*b["kg"]*p["dT_max"]))
    n = max(nE, nP, nR, nT)*extra
    why = max((nE, "energy"), (nP, "peak current"), (nR, "continuous current"), (nT, "temperature"))[1]
    return n, why

def finish(m, d, p=P):
    T, avg = stats(d)
    b = BATT[m["bk"]]
    m["loss_frac"] = m["loss_W"]/avg
    m["life"] = life_cycles(b, m["dT"], m["c_rms"], p)
    kwh = m["nb"]*b["Wh"]/1000
    m["kwh"] = kwh
    m["cost_b"] = kwh*b["price"]
    m["cost_c"] = (m["nc"]*FAST[m["fk"]]["Wh"]/1000*FAST[m["fk"]]["price"]*p.get("fast_price_mult", 1.0)) if m.get("fk") else 0.0
    m["cost_v"] = m.get("conv_kW", 0.0)*p["conv_usd_kw"]
    m["capex"] = m["cost_b"]+m["cost_c"]+m["cost_v"]
    # lifetime cost over p["years"]: battery replacements, fast store replacements, losses
    thru_y = avg*d["hours"]*d["per_day"]*365/1000
    cyc_y = thru_y/kwh
    m["cyc_y"] = cyc_y
    batt_life_y = min(m["life"]/max(cyc_y, 1e-9), 15.0)
    m["batt_years"] = batt_life_y
    nb_sets = p["years"]/batt_life_y
    nc_sets = 0.0
    if m.get("fk"):
        f = FAST[m["fk"]]
        pulses_y = d["hours"]*3600/T*d["per_day"]*365
        # partial swings count by energy share
        share = min(1.0, m.get("swing_J", 0)/(m["nc"]*f["J"]))
        fc_y = pulses_y*share
        nc_sets = p["years"]/min(f["cycles"]/max(fc_y, 1e-9), 15.0)
        m["fast_cyc_y"] = fc_y
    loss_y = m["loss_W"]*d["hours"]*d["per_day"]*365/1000
    m["loss_kwh_y"] = loss_y
    m["tco"] = m["cost_b"]*nb_sets + m["cost_c"]*nc_sets + m["cost_v"] + loss_y*p["elec"]*p["years"]
    return m

def alone(bk, d, p=P, extra=1.0):
    n, why = size_batt(bk, d["seg"], d, p, extra)
    loss, c, dT = batt_eval(bk, n, d["seg"], d, p)
    b = BATT[bk]
    return finish(dict(kind="alone", bk=bk, fk=None, nb=n, nc=0.0, why=why, mass=n*b["kg"]*p["pack_b"],
                       loss_W=loss, c_rms=c, dT=dT, conv_kW=0.0), d, p)

def swing(seg, Pb):
    """Peak-to-peak of the cumulative energy the fast store must move."""
    e = 0.0; lo = hi = 0.0
    for t, pw in seg:
        e += (pw-Pb)*t; lo = min(lo, e); hi = max(hi, e)
    return hi-lo

def active(bk, fk, d, two=False, p=P, over=1.0, extra=1.0):
    """One converter on the fast store (two=True adds one on the battery). Battery holds flat power."""
    b = BATT[bk]; f = FAST[fk]; eta = p["conv_eta"]
    T, avg = stats(d)
    seg = d["seg"]
    # losses of the fast branch iterated to a flat battery power
    Pb = avg
    for _ in range(8):
        dev = [(t, pw-Pb) for t, pw in seg]
        # fast store terminal power: delivering needs /eta, absorbing gives *eta
        fs = [(t, (x/eta if x > 0 else x*eta)) for t, x in dev]
        sw = swing(fs, 0.0)
        pk = max(abs(x) for _, x in fs)
        rmsP = math.sqrt(sum(t*x*x for t, x in fs)/T)
        nE = sw/f["J"]
        nI = pk/(f["Vmin"]*f["Ipk"])
        nR = rmsP/(f["Vmid"]*f["Irms"])
        # keep IR drop under 25 percent of the window
        nD = math.sqrt(pk*f["R"]/(f["Vmin"]*0.25*(f["Vmax"]-f["Vmin"])))
        nc = max(nE, nI, nR, nD, 1e-9)*over
        # mean operating voltage over the swing actually used
        vlo2 = max(f["Vmin"]**2, f["Vmax"]**2 - 2*sw/(f["C"]*nc))
        vop = math.sqrt((f["Vmax"]**2+vlo2)/2)
        cap_loss = (rmsP/(nc*vop))**2*f["R"]*nc
        conv_loss = sum(t*(x*(1/eta-1) if x > 0 else -x*(1-eta)) for t, x in dev)/T
        Pb_new = avg + cap_loss + conv_loss
        if abs(Pb_new-Pb) < 1e-9*avg: Pb = Pb_new; break
        Pb = Pb_new
    Pbat = Pb/eta if two else Pb
    bseg = [(T, Pbat)]
    dd = dict(d, seg=bseg)
    nb, why = size_batt(bk, bseg, dd, p, extra)
    bl, c, dT = batt_eval(bk, nb, bseg, dd, p)
    conv_kW = pk/1000 + (Pb/1000 if two else 0.0)
    loss = bl + cap_loss + conv_loss + ((Pbat-Pb) if two else 0.0)
    mass = nb*b["kg"]*p["pack_b"] + nc*f["kg"]*p["pack_c"] + conv_kW*p["conv_kg_kw"]
    return finish(dict(kind="two" if two else "one", bk=bk, fk=fk, nb=nb, nc=nc, why=why, mass=mass,
                       loss_W=loss, c_rms=c, dT=dT, conv_kW=conv_kW, swing_J=sw, cap_loss=cap_loss,
                       conv_loss=conv_loss, batt_loss=bl, Pb=Pbat), d, p)

def passive_split(b, f, nb, nc, seg, reps=None):
    """Battery (OCV + Rb) in parallel with capacitor (C + Rc). Periodic steady state, closed form per segment.
    Returns battery power per segment (mean), peak battery power, and losses."""
    # capacitor string built to the battery voltage: k capacitor cells per battery cell in series
    k = b["V"]/(f["Vmax"]*0.95)
    Rb = b["R"]/nb; Rc = f["R"]*k*k/nc; C = f["C"]*nc/(k*k)
    tau = (Rb+Rc)*C
    T = sum(t for t, _ in seg)
    # state v = capacitor voltage relative to battery OCV
    v = 0.0
    out = []
    nrep = int(min(400, max(3, 8*tau/T+2)))
    for k in range(nrep):
        out = []
        for t, pw in seg:
            I = pw/b["V"]
            vinf = -I*Rb
            v0 = v
            a = math.exp(-t/tau)
            v = vinf + (v0-vinf)*a
            # mean capacitor current over segment
            Ic_mean = C*(v0-v)/t
            Ib_mean = I - Ic_mean
            Ib_end = I - (v-vinf)/(Rb+Rc)
            Ib_start = I - (v0-vinf)/(Rb+Rc)
            # integrals of squared currents
            d0 = (v0-vinf)/(Rb+Rc)
            i1 = d0*tau*(1-a)
            i2 = d0*d0*tau/2*(1-a*a)
            Ib2 = I*I*t - 2*I*i1 + i2
            out.append((t, Ib_mean*b["V"], max(Ib_start, Ib_end)*b["V"], Ib2*Rb, i2*Rc, min(Ib_start, Ib_end)*b["V"]))
    return out

def passive(bk, fk, d, p=P, ratio=0.1, extra=1.0):
    """Passive parallel. ratio = fast store cell mass / battery cell mass."""
    b = BATT[bk]; f = FAST[fk]
    T, avg = stats(d)
    nb, why = size_batt(bk, d["seg"], d, p)
    # iterate: capacitor share reduces battery peak
    for _ in range(6):
        nc = ratio*nb*b["kg"]/f["kg"]
        sp = passive_split(b, f, nb, nc, d["seg"])
        bseg = []
        for t, pm, ppk, lb, lc, pmn in sp:
            bseg.append((t, ppk)); bseg.append((0.0, pmn))
        n2, why = size_batt(bk, bseg, d, p, rms_override=math.sqrt(sum(s[3] for s in sp)/T*nb/b["R"])*b["V"])
        n2 = max(n2, avg*d["hours"]/(b["Wh"]*p["dod"]))
        if abs(n2-nb) < 1e-4*nb: nb = n2; break
        nb = max(n2, 0.5*(nb+n2)) if n2 > nb else 0.5*(nb+n2)
    nb *= extra
    nc = ratio*nb*b["kg"]/f["kg"]
    sp = passive_split(b, f, nb, nc, d["seg"])
    lb = sum(s[3] for s in sp)/T; lc = sum(s[4] for s in sp)/T
    c = math.sqrt(lb/(nb*b["R"]))/b["Ah"]
    dT = lb/(p["hA_per_kg"]*nb*b["kg"])
    pk_load = max(abs(pw) for _, pw in d["seg"]); pk_b = max(max(abs(s[2]), abs(s[5])) for s in sp)
    return finish(dict(kind="passive", bk=bk, fk=fk, nb=nb, nc=nc, why=why,
                       mass=nb*b["kg"]*p["pack_b"]+nc*f["kg"]*p["pack_c"], loss_W=lb+lc, c_rms=c, dT=dT,
                       conv_kW=0.0, swing_J=0.0, peak_cut=1-pk_b/pk_load, batt_loss=lb, cap_loss=lc), d, p)

def best_passive(bk, fk, d, key="mass", p=P):
    ex = (1.0,) if key == "mass" else (1.0, 1.25, 1.5, 2.0)
    return min((passive(bk, fk, d, p, r, e) for r in (0.02, 0.05, 0.1, 0.2, 0.4) for e in ex), key=lambda m: m[key])

def best_active(bk, fk, d, two=False, key="mass", p=P):
    ex = (1.0,) if key == "mass" else (1.0, 1.25, 1.5, 2.0)
    return min((active(bk, fk, d, two, p, o, e) for o in (1.0, 1.5, 2.0) for e in ex), key=lambda m: m[key])

def best_alone(bk, d, key="mass", p=P):
    if key == "mass": return alone(bk, d, p)
    return min((alone(bk, d, p, e) for e in (1.0, 1.25, 1.5, 2.0)), key=lambda m: m[key])

def fast_alone(fk, d, p=P):
    """Fast store alone (the blended one-cell reading)."""
    f = FAST[fk]; T, avg = stats(d)
    pk = max(pw for _, pw in d["seg"])
    nc = max(avg*d["hours"]/f["Wh"], pk/(f["Vmin"]*f["Ipk"]))
    rmsP = math.sqrt(sum(t*pw*pw for t, pw in d["seg"])/T)
    loss = (rmsP/(nc*f["Vmid"]))**2*f["R"]*nc
    return dict(kind="fast_alone", fk=fk, nc=nc, mass=nc*f["kg"]*p["pack_c"], loss_W=loss, loss_frac=loss/avg,
                capex=nc*f["Wh"]/1000*f["price"])
