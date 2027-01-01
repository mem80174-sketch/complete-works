"""Mode selector, split-cell high-energy side, sensitivities and partner combinations."""
import json, math, os, sys, itertools, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "021-heat-activated-split-cells"))
import hybrid as hy
from hybrid import *
from system import arrange, mass_per_kwh, day
t0 = time.time()
O = {}

def with_p(**kw):
    p = dict(P); p.update(kw); return p

# ---- sensitivities on the filed walk point r=10, 1 s and a stationary host
sens = []
d10 = pulse_duty("w", 1000, 10, 1.0)
for name, kw in (("base", {}), ("light converter 0.1 kg/kW", dict(conv_kg_kw=0.1)), ("converter 99 percent", dict(conv_eta=0.99)),
                 ("capacitor pack 1.2", dict(pack_c=1.2)), ("fast store price x0.1", dict(fast_price_mult=0.1)),
                 ("weak cooling 0.5 W/K/kg", dict(hA_per_kg=0.5)), ("strong cooling 5", dict(hA_per_kg=5.0))):
    p = with_p(**kw)
    row = dict(case=name)
    for lab, d in (("r10_1s", d10), ("r5_1s", pulse_duty("w", 1000, 5, 1.0)), ("r3_10s", pulse_duty("w", 1000, 3, 10.0))):
        al = {bk: alone(bk, d, p)["mass"] for bk in BATT}
        pr = min(active(bk, fk, d, p=p)["mass"] for bk in ("LFP_E", "NMC_E") for fk in FAST)
        row[lab] = dict(best_alone=min(al.values()), energy_alone=min(al["LFP_E"], al["NMC_E"]), pair=pr)
    st = pulse_duty("plant", 500000, 3.0, 5.0, hours=2.0, base=0.7, per_day=6)
    a = best_alone("LFP_E", st, "tco", p); b = best_active("LFP_E", "SC3000", st, key="tco", p=p)
    row["plant_tco"] = dict(alone=a["tco"], pair=b["tco"])
    sens.append(row)
O["sens"] = sens

# walk with light converter
cnt = {}
for lab, kw in (("base", {}), ("light converter", dict(conv_kg_kw=0.1))):
    p = with_p(**kw); w1 = w2 = 0; n = 0
    for r in (2, 3, 5, 10, 20, 50, 100):
        for tp in (0.1, 1, 10, 60, 600):
            d = pulse_duty("w", 1000, r, tp); n += 1
            al = {bk: alone(bk, d, p)["mass"] for bk in BATT}
            pr = min(active(bk, fk, d, p=p)["mass"] for bk in ("LFP_E", "NMC_E") for fk in FAST)
            w1 += pr < min(al.values()); w2 += pr < min(al["LFP_E"], al["NMC_E"])
    cnt[lab] = dict(n=n, lighter_than_any_battery=w1, lighter_than_energy_battery=w2)
O["walk_counts"] = cnt

# ---- mode selector on installed hardware across a mixed day
def selector(bk, fk, design, windows, p=P):
    m = active(bk, fk, design, p=p)
    b, f = BATT[bk], FAST[fk]
    res = []
    for w, share in windows:
        T, avg = stats(w)
        # battery-only on the installed battery
        lb, cb, dTb = batt_eval(bk, m["nb"], w["seg"], w, p)
        pk = max(pw for _, pw in w["seg"])
        lim = b["c_pulse"] if w["tp"] <= 10 else b["c_cont"]
        ok_b = pk/(m["nb"]*b["V"]*b["Ah"]) <= lim and cb <= b["c_cont"]
        # pair mode on installed hardware
        dev = [(t, pw-avg) for t, pw in w["seg"]]
        fs = [(t, x/p["conv_eta"] if x > 0 else x*p["conv_eta"]) for t, x in dev]
        sw = swing(fs, 0.0); pkf = max(abs(x) for _, x in fs)
        ok_p = sw <= m["nc"]*f["J"]*1.001 and pkf/1000 <= m["conv_kW"]*1.05
        rmsP = math.sqrt(sum(t*x*x for t, x in fs)/T)
        cl = (rmsP/(m["nc"]*f["Vmid"]))**2*f["R"]*m["nc"]
        vl = sum(t*(x*(1/p["conv_eta"]-1) if x > 0 else -x*(1-p["conv_eta"])) for t, x in dev)/T
        lp, cp_, dTp = batt_eval(bk, m["nb"], [(T, avg+cl+vl)], w, p)
        loss_p = lp+cl+vl
        life_b = life_cycles(b, dTb, cb, p); life_p = life_cycles(b, dTp, cp_, p)
        # cost per hour of operation: losses plus battery wear
        wear = m["cost_b"]
        cost_b = lb/1000*p["elec"] + wear*avg/1000/(m["kwh"]*life_b)
        cost_p = loss_p/1000*p["elec"] + wear*avg/1000/(m["kwh"]*life_p)
        ok_f = False
        opts = []
        if ok_b: opts.append((cost_b, "battery-only", lb))
        if ok_p: opts.append((cost_p, "pair", loss_p))
        if ok_f: opts.append(((cl+vl)/1000*p["elec"], "fast-store-led", cl+vl))
        pick = min(opts) if opts else (float("nan"), "infeasible", float("nan"))
        res.append(dict(window=w["name"], share=share, pick=pick[1], loss_sel=pick[2], loss_b=lb if ok_b else None,
                        loss_p=loss_p if ok_p else None, cost_sel=pick[0], cost_b=cost_b if ok_b else None, cost_p=cost_p if ok_p else None))
    return m, res
design = pulse_duty("design", 10000, 10, 2.0, hours=1.0, base=0.5)
wins = [(pulse_duty("steady", 10000, 1.2, 30, 1.0, base=0.9), 0.5), (pulse_duty("moderate", 10000, 2, 5, 1.0, base=0.7), 0.3),
        (design, 0.15), (pulse_duty("long surge", 10000, 1.15, 60, 1.0, base=0.9), 0.05)]
m, res = selector("LFP_E", "SC3000", design, wins)
O["selector"] = dict(installed_mass=m["mass"], windows=res,
                     loss_sel=sum(r["share"]*r["loss_sel"] for r in res),
                     loss_always_pair=sum(r["share"]*(r["loss_p"] if r["loss_p"] is not None else r["loss_b"]) for r in res),
                     burst_seconds_fast_led=m["nc"]*FAST["SC3000"]["J"]/10000)

# ---- split-cell high-energy side
def split_hybrid(d, pair="Fe/FeO", kind="oxide", Tc=750, fk="SC3000", j=0.2, usd_kw=2400.0):
    c = arrange(pair, kind, Tc, j, "one_one")
    T, avg = stats(d); pk = max(pw for _, pw in d["seg"])
    kwh = avg*d["hours"]/1000
    mm = mass_per_kwh(pair, c)
    f = FAST[fk]
    dev = [(t, pw-avg) for t, pw in d["seg"]]
    fs = [(t, x/0.97 if x > 0 else x*0.97) for t, x in dev]
    sw = swing(fs, 0.0); pkf = max(abs(x) for _, x in fs)
    rmsP = math.sqrt(sum(t*x*x for t, x in fs)/T)
    nc = max(sw/f["J"], pkf/(f["Vmin"]*f["Ipk"]), rmsP/(f["Vmid"]*f["Irms"]), math.sqrt(pkf*f["R"]/(f["Vmin"]*0.25*(f["Vmax"]-f["Vmin"]))))
    fast_kg = nc*f["kg"]*P["pack_c"] + pkf/1000*P["conv_kg_kw"]
    fast_usd = nc*f["Wh"]/1000*f["price"] + pkf/1000*P["conv_usd_kw"]
    store_kg = kwh*mm["kg_per_kwh"]
    # stack area scales with rated power; mass_per_kwh assumed 4 h
    stack4 = mm["m2_per_kw"]*10/4*kwh
    base_kg = store_kg-stack4
    def kg(kw): return base_kg + kw*mm["m2_per_kw"]*10
    alone_kg = kg(pk/1000); hyb_kg = kg(avg/1000)+fast_kg
    alone_usd = pk/1000*usd_kw + 20*kwh; hyb_usd = avg/1000*usd_kw + 20*kwh + fast_usd
    return dict(cell_rte=c["rte"], area_ratio=avg/pk, alone_kg=alone_kg, hybrid_kg=hyb_kg, alone_usd=alone_usd, hybrid_usd=hyb_usd,
                m2_alone=pk/1000*mm["m2_per_kw"], m2_hybrid=avg/1000*mm["m2_per_kw"])
sh = {}
for r in (2, 3, 5, 10):
    d = pulse_duty("s", 100000, r, 5.0, hours=4.0)
    sh[f"r{r}"] = split_hybrid(d)
    sh[f"r{r}_future_cost"] = split_hybrid(d, usd_kw=841)
d = pulse_duty("s", 100000, 3, 5.0, hours=4.0)
sh["r3_LFP_baseline"] = {k: alone("LFP_E", d)[k] for k in ("mass", "capex", "loss_frac")}
O["split_hybrid"] = sh

# ---- partner combinations
C = {}
veh = pulse_duty("vehicle", 15000, 4.0, 8.0, hours=2.0, base=0.6, regen=1.5, per_day=1)
# regeneration capture: share of returned energy accepted
def regen_capture(bk, d, m):
    b = BATT[bk]; lim = m["nb"]*b["V"]*b["Ah"]*b["c_chg"]
    tot = sum(-pw*t for t, pw in d["seg"] if pw < 0); got = sum(min(-pw, lim)*t for t, pw in d["seg"] if pw < 0)
    return got/tot
nE = 15000*2/(BATT["NMC_E"]["Wh"]*0.8)
veh2 = pulse_duty("vehicle hard regen", 15000, 6.0, 5.0, hours=2.0, base=0.6, regen=4.0)
C["regen"] = dict(mild=regen_capture("NMC_E", veh, dict(nb=nE)), hard=regen_capture("NMC_E", veh2, dict(nb=nE)), pair_capture=0.97)
# elevator bin regeneration from the earlier combine: 6.057 kWh/day lift
C["bin_regen_kwh_day"] = dict(LFP=6.057*0.97*0.97, pair=6.057*0.97*0.97*0.97)

# hex layers: packing and bus length
C["hex_layers"] = dict(hex_fill=math.pi/(2*math.sqrt(3)), square_fill=math.pi/4,
                       bus_loss_share_note="bus resistance assumed 5 percent of cell resistance; halving bus length saves 2.5 percent of battery loss")

# width-switched coolant channels and salt cooling: effect on life
for lab, kw in (("base", {}), ("salt-cooled air 5 K lower", dict(T_amb=20.0)), ("switched channels +30 percent hA", dict(hA_per_kg=2.6))):
    p = with_p(**kw)
    dd = pulse_duty("furnace", 1000000, 2.5, 5.0, hours=0.5, base=0.6, per_day=20)
    a = alone("NMC_E", dd, p); b = active("NMC_E", "SC3000", dd, p=p)
    C["cool_"+lab] = dict(alone_life=a["life"], pair_life=b["life"], alone_mass=a["mass"], pair_mass=b["mass"])

# super-battery aluminum-sulfur stage as high-energy side: break-even on unmeasured pack figures
sb = []
for whkg in (150, 250, 400):
    for crate in (1, 3, 10):
        cellx = dict(name="Al-S", Ah=10, V=1.0, kg=10/whkg, R=0.05*1.0/10/crate, c_cont=crate, c_pulse=crate*1.5, c_chg=crate, cycles=500, price=20.0, vmin=0.5, Wh=10.0)
        BATT["ALS"] = cellx
        dd = pulse_duty("v", 15000, 4, 8.0, hours=2.0, base=0.6, regen=1.5)
        a = alone("ALS", dd); b = active("ALS", "SC3000", dd)
        sb.append(dict(whkg=whkg, crate=crate, alone=a["mass"], pair=b["mass"]))
del BATT["ALS"]
C["super_battery"] = sb

# fuel mix: solid oxide fuel cell as the steady source with a buffer
fm = []
for r in (2, 3, 5):
    dd = pulse_duty("fm", 50000, r, 10.0, hours=8.0, base=0.6)
    T, avg = stats(dd)
    dev = [(t, pw-avg) for t, pw in dd["seg"]]
    sw = swing(dev, 0.0)
    pkd = max(x for _, x in dev); mnd = -min(x for _, x in dev)
    rmsd = math.sqrt(sum(t*x*x for t, x in dev)/T)
    opts = {}
    for bk, b in BATT.items():
        n = max(sw/3600/(b["Wh"]*0.2), pkd/(b["V"]*b["Ah"]*b["c_pulse"]), mnd/(b["V"]*b["Ah"]*b["c_chg"]), rmsd/(b["V"]*b["Ah"]*b["c_cont"]))
        opts[bk] = n*b["kg"]*P["pack_b"]
    for fk, f in FAST.items():
        n = max(sw/f["J"], pkd/(f["Vmin"]*f["Ipk"]), rmsd/(f["Vmid"]*f["Irms"]))
        opts[fk] = n*f["kg"]*P["pack_c"]
    bk = min(opts, key=opts.get)
    fm.append(dict(r=r, best=bk, kg=opts[bk], LFP_E=opts["LFP_E"], LFP_P=opts["LFP_P"], SC3000=opts["SC3000"], LIC3300=opts["LIC3300"]))
C["fuel_mix_buffer"] = fm

# capped pocket buffer (<=0.2 percent of pack energy)
pb = []
for r, tp in ((3, 0.1), (3, 1.0), (10, 0.1), (10, 1.0)):
    dd = pulse_duty("pb", 1000, r, tp)
    m = active("LFP_E", "SC3000", dd)
    share = m["nc"]*FAST["SC3000"]["Wh"]/(m["kwh"]*1000)
    pb.append(dict(r=r, tp=tp, needed_share=share, fits_0p2pct=share <= 0.002))
C["pocket_buffer"] = pb

# GEM power body: cells embedded in gel, gel share 30 percent of mass
dd = pulse_duty("gem", 500, 5, 1.0, hours=1.0, base=0.5)
a = alone("NMC_E", dd); b = active("NMC_E", "SC100", dd)
C["gem_body"] = dict(alone=a["mass"]/0.7, pair=b["mass"]/0.7)

# HyperID / crystal as the controller: controller power is a small fixed load
C["controller_overhead"] = dict(assumed_W=5.0, share_of_1kW=0.005)

# keyed sensor admission: latency of the admission room vs pulse length
C["keyed_admission"] = [dict(latency_ms=L, tp=tp, unshaved_share=min(1, L/1000/tp)) for L in (1, 10, 100) for tp in (0.1, 1.0)]

# control layer: look-ahead lets the fast store be pre-charged to the top before a known pulse
dd = pulse_duty("la", 10000, 4, 2.0, hours=1.0, base=0.5)
full = active("LFP_E", "SC3000", dd)
# without look-ahead the store sits mid-window, so twice the bank is needed
half = active("LFP_E", "SC3000", dd, over=2.0)
C["lookahead"] = dict(with_lookahead=full["mass"], without=half["mass"])

# engine: electric pump start on the hybrid rocket feed
dd = pulse_duty("pump", 50000, 2.0, 2.0, hours=0.05, base=0.8)
a = min((alone(bk, dd) for bk in BATT), key=lambda x: x["mass"]); b = min((active(bk, fk, dd) for bk in ("LFP_E", "NMC_E") for fk in FAST), key=lambda x: x["mass"])
C["rocket_feed_pump"] = dict(alone=a["mass"], bk=a["bk"], pair=b["mass"])

# 200 MPGe car: mass saving effect on consumption, about 0.6 percent per 1 percent vehicle mass
C["car_mass_effect"] = dict(note="each 10 kg on a 2000 kg car is about 0.3 percent of consumption")

# partial shaving search: battery carries part of the peak
def partial(bk, fk, d, s, p=P):
    T, avg = stats(d)
    bseg = [(t, avg + (pw-avg)*(1-s)) for t, pw in d["seg"]]
    fseg = [(t, (pw-avg)*s) for t, pw in d["seg"]]
    f = FAST[fk]; eta = p["conv_eta"]
    fs = [(t, x/eta if x > 0 else x*eta) for t, x in fseg]
    sw = swing(fs, 0.0); pk = max(abs(x) for _, x in fs)
    rmsP = math.sqrt(sum(t*x*x for t, x in fs)/T)
    nc = max(sw/f["J"], pk/(f["Vmin"]*f["Ipk"]), rmsP/(f["Vmid"]*f["Irms"]), math.sqrt(pk*f["R"]/(f["Vmin"]*0.25*(f["Vmax"]-f["Vmin"]))), 1e-9)
    cl = (rmsP/(nc*f["Vmid"]))**2*f["R"]*nc
    vl = sum(t*(x*(1/eta-1) if x > 0 else -x*(1-eta)) for t, x in fseg)/T
    bseg = [(t, pw+cl+vl) for t, pw in bseg]
    nb, why = size_batt(bk, bseg, d, p)
    lb, c, dT = batt_eval(bk, nb, bseg, d, p)
    b = BATT[bk]
    return finish(dict(kind="partial", bk=bk, fk=fk, nb=nb, nc=nc, why=why, mass=nb*b["kg"]*p["pack_b"]+nc*f["kg"]*p["pack_c"]+pk/1000*p["conv_kg_kw"],
                       loss_W=lb+cl+vl, c_rms=c, dT=dT, conv_kW=pk/1000, swing_J=sw, s=s), d, p)

# best combination search over hosts
hosts = {
 "computing rack": pulse_duty("rack", 20000, 1.8, 2.0, hours=0.25, base=0.6, per_day=24),
 "spider work unit": pulse_duty("spider", 3000, 4.0, 3.0, hours=2.0, base=0.5, regen=1.0, per_day=2),
 "steel furnace": pulse_duty("furnace", 1000000, 2.5, 5.0, hours=0.5, base=0.6, per_day=20),
 "vehicle": veh,
 "stationary pulsed plant": pulse_duty("plant", 500000, 3.0, 5.0, hours=2.0, base=0.7, per_day=6),
 "short high pulses r10 1s": pulse_duty("w", 1000, 10, 1.0),
}
best = {}
for hn, dd in hosts.items():
    rows = []
    for bk in ("LFP_E", "NMC_E"):
        for fk in FAST:
            for s in (0.25, 0.5, 0.75, 1.0):
                for cool, kw in (("plain", {}), ("salt cooling", dict(T_amb=20.0)), ("salt cooling + switched channels", dict(T_amb=20.0, hA_per_kg=2.6))):
                    m = partial(bk, fk, dd, s, with_p(**kw))
                    # cooling add-on cost: 5 percent of battery mass and $20 per kWh of battery per feature (assumed)
                    nf = 0 if cool == "plain" else (1 if cool == "salt cooling" else 2)
                    m["mass"] *= 1+0.05*nf; m["tco"] += 20*m["kwh"]*nf
                    rows.append(dict(bk=bk, fk=fk, s=s, cool=cool, mass=m["mass"], tco=m["tco"], loss=m["loss_frac"], life=m["life"]))
    base_m = min((alone(bk, dd) for bk in BATT), key=lambda x: x["mass"])
    base_t = min((best_alone(bk, dd, "tco") for bk in BATT), key=lambda x: x["tco"])
    best[hn] = dict(lightest=min(rows, key=lambda x: x["mass"]), cheapest=min(rows, key=lambda x: x["tco"]),
                    base_mass=dict(bk=base_m["bk"], mass=base_m["mass"]), base_tco=dict(bk=base_t["bk"], tco=base_t["tco"]))
O["best"] = best
O["combos"] = C
json.dump(O, open(os.path.join(H, "combos.json"), "w"), indent=1, default=str)
print("done", round(time.time()-t0, 1))
