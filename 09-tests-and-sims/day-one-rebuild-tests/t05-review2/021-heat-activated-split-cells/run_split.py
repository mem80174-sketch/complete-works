import json, os, sys, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from system import *
H = os.path.dirname(os.path.abspath(__file__))
t0 = time.time
R = {}
def rnd(d): return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in d.items}

# validation
R["validation"] = dict(
    water_share_800K=thermo("H2/H2O", 526.85)["share"], water_share_1000K=thermo("H2/H2O", 726.85)["share"],
    mo_emf_550=thermo("Mo/MoO2", 550, 0.21)["E"],
    repcec_600=cell("H2/H2O", "proton", 600, 0.14, 0.84, 0.21)["rte"],
    fe_550=cell("Fe/Fe3O4", "proton", 550, 0.1, pO2=0.21)["rte"],
    fe_500=cell("Fe/Fe3O4", "proton", 500, 0.1, pO2=0.21)["rte"],
    mo_550=cell("Mo/MoO2", "oxide", 550, 0.1, pO2=0.21)["rte"],
    teg_300=teg(300), orc_180=orc(180), orc_300=orc(300))

# chemistries and arrangements
chem = []
for pair in PAIRS:
    for kind, Tc in (("proton", 450), ("proton", 500), ("proton", 550), ("proton", 600), ("oxide", 650), ("oxide", 750), ("oxide", 850)):
        if pair == "Fe/FeO" and Tc < 570: continue
        if pair == "Fe/Fe3O4" and Tc > 700: continue
        for mode in ("open", "one_one", "both"):
            c = arrange(pair, kind, Tc, 0.1, mode)
            if not c: continue
            m = mass_per_kwh(pair, c)
            chem.append(dict(pair=pair, kind=kind, Tc=Tc, mode=mode, E=c["E"], rte=c["rte"], Wcm2=c["Wcm2"],
                             share=c["share"], q_chg=c["q_chg"], whkg=m["whkg"], m2kw=m["m2_per_kw"]))
R["chem"] = [rnd(x) for x in chem]

# Hosts: exhaust C, hours on per day, exhaust heat kW available above 100 C, store kWh
HOSTS = [
 ("gas engine generator", 480, 24, 1000, 100),
 ("gas engine generator, one shift", 480, 8, 1000, 100),
 ("gas turbine", 500, 24, 5000, 1000),
 ("car exhaust", 750, 2, 20, 5),
 ("truck diesel", 450, 10, 100, 20),
 ("steel heating furnace", 950, 24, 2000, 100),
 ("cement kiln", 550, 24, 5000, 1000),
 ("waste incinerator", 900, 24, 5000, 1000),
 ("computing campus firm generator", 500, 24, 20000, 1000),
 ("spider factory fuel cell and turbine hybrid", 600, 12, 200, 50),
 ("air crane", 600, 4, 100, 10),
 ("waste-to-energy hub engine", 480, 16, 500, 100),
 ("ground version of the engine", 700, 8, 200, 50),
 ("the steel furnace off-gas", 1000, 20, 2000, 100),
 ("coal refinery sub-furnace", 700, 24, 1000, 100),
 ("fuel mix solid oxide fuel cell", 700, 12, 100, 20),
 ("super-battery fuel cell stage", 700, 2, 20, 5),
 ("grid backup generator", 480, 2, 1000, 100),
]
def host_case(name, Tex, hrs, Qkw, kwh, mode="one_one", pair=None, j=0.1, store=0.0, ins=0.1, scale=1.0, bedscale=1.0, layout="graded"):
    res = []
    zones = []
    if layout in ("graded", "oxide") and Tex >= 650: zones.append(("oxide", min(Tex-50, 850), 600))
    if layout in ("graded", "proton") and Tex >= 450: zones.append(("proton", min(Tex-50, 600), 400))
    for kind, Tc, Tlo in zones:
        pr = pair or ("Fe/FeO" if Tc >= 600 else "Fe/Fe3O4")
        c = arrange(pr, kind, Tc, j, mode, scale, bedscale)
        if not c: continue
        Tmin = max(Tlo, Tc-50)
        # exhaust heat above the cell temperature
        Qav = Qkw*max(0.0, (Tex-Tc))/(Tex-100)
        d = day(c, kwh, Tc, Tmin, hrs, Qav, store_kg=store*kwh, ins=ins)
        res.append(dict(kind=kind, Tc=Tc, pair=pr, cell_rte=c["rte"], Qav=Qav, hold=hold_h(kwh, Tc, Tmin, store*kwh, ins=ins), **d))
    return res

hosts = []
for h in HOSTS:
    for layout in ("graded", "oxide", "proton"):
        for mode in ("one_one", "open", "both"):
            for z in host_case(*h, mode=mode, layout=layout):
                hosts.append(rnd(dict(host=h[0], Tex=h[1], hrs=h[2], kwh=h[4], layout=layout, mode=mode, **z)))
    for z in host_case(*h, mode="one_one", pair="H2/H2O"):
        hosts.append(rnd(dict(host=h[0], Tex=h[1], hrs=h[2], kwh=h[4], layout="graded H2", mode="one_one", **z)))
    # with a heat store of 2 kg per kWh
    for z in host_case(*h, mode="one_one", store=2.0):
        hosts.append(rnd(dict(host=h[0], Tex=h[1], hrs=h[2], kwh=h[4], layout="graded+store", mode="one_one", **z)))
    # no hold credit: heater keeps the stack at Tc whenever host is off
    for z in host_case(*h, mode="one_one"):
        off = 24-h[2]
        nocred = z["loss_W"]*off/1000
        hosts.append(rnd(dict(host=h[0], layout="no hold credit", kind=z["kind"], heater_kwh=nocred)))
R["hosts"] = hosts

# graded share of exhaust heat
gr = []
for Tex in (500, 600, 700, 800, 900, 1000):
    tot = Tex-100
    ox = max(0, Tex-600)/tot; pr = max(0, min(Tex, 600)-400)/tot
    gr.append(dict(Tex=Tex, oxide=ox, proton_only=max(0, Tex-400)/tot, graded=ox+pr))
R["graded"] = gr

# hold time table
R["hold"] = [dict(kwh=kwh, store=s, ins=ins, h=hold_h(kwh, 550, 500, s, ins=ins)) for kwh in (10, 100, 1000) for s in (0, 100, 1000) for ins in (0.05, 0.1, 0.2)]

# sensitivity on 100 kWh at 550 C proton, one_one, 24 h host
sens = []
for j in (0.05, 0.1, 0.2, 0.4):
    for bs in (0.0, 0.5, 1.0):
        c = arrange("Fe/Fe3O4", "proton", 550, j, "one_one", bedscale=bs)
        d = day(c, 100, 550, 500, 24, 200)
        sens.append(dict(j=j, bed=bs, cell=c["rte"], sys=d["rte"], m2kw=mass_per_kwh("Fe/Fe3O4", c)["m2_per_kw"]))
R["sens"] = [rnd(x) for x in sens]

# break-even resistance to match 92 percent system round trip
be = {}
for kind, Tc, pr in (("proton", 550, "Fe/Fe3O4"), ("oxide", 800, "Fe/FeO"), ("proton", 550, "H2/H2O")):
    th = thermo(pr, Tc, 1.0)
    need = 0.92/(0.98**2*0.99)
    # (E-x)/(E+x) = need
    x = th["E"]*(1-need)/(1+need)
    be[f"{pr} {kind} {Tc}"] = dict(cell_rte_needed=need, R_needed_at_0p1=x/0.1, R_now=asr(kind, Tc)+bed(pr, Tc))
R["breakeven"] = be

# chip or rack heat
chip = []
for Th in (45, 60, 85, 100):
    carnot = 1-298.15/(Th+273.15)
    chip.append(dict(Th=Th, carnot=carnot, teg=teg(Th, 25), trec_lab=0.0176 if Th == 60 else None))
# electrically heated split cell beside a rack: no host heat above 400 C
c = arrange("Fe/Fe3O4", "proton", 550, 0.1, "one_one")
d = day(c, 100, 550, 500, 24, 0.0)
R["chip"] = dict(rows=chip, electric_heated=rnd(d))

# filed heat-storage version and cascade
filed = []
for Tex in (300, 480, 750, 950):
    tot = Tex-40
    usable = (Tex-100)/tot
    e_teg = teg(Tex)*usable
    e_teg80 = teg(Tex, 80)*(Tex-120)/tot
    heat80 = (Tex-120)/tot - e_teg80
    e_orc = orc(Tex)*(Tex-120)/tot
    filed.append(dict(Tex=Tex, modeC_heat=usable, modeM_elec=e_teg, modeP_elec=e_teg80, modeP_heat=heat80, orc_elec=e_orc))
R["filed"] = [rnd(x) for x in filed]

# Whole-site comparison: same exhaust, 1000 kW exhaust heat at 480 C and 900 C, 24 h
site = []
for Tex in (480, 900):
    Q = 1000.0
    orc_kw = Q*orc(Tex)*(Tex-120)/(Tex-40)
    teg_kw = Q*teg(Tex)*(Tex-100)/(Tex-40)
    kind, Tc, pr = ("proton", 450, "H2/H2O") if Tex < 650 else ("oxide", 800, "Fe/FeO")
    c = arrange(pr, kind, Tc, 0.1, "one_one")
    d = day(c, 1000, Tc, Tc-50 if Tc > 650 else 400, 24, Q*(Tex-Tc)/(Tex-100))
    # storage loss per day for 1000 kWh cycled
    split_loss = 1000/d["rte"]-1000
    lfp_loss = 1000/0.92-1000
    site.append(dict(Tex=Tex, orc_kwh_day=orc_kw*24, teg_kwh_day=teg_kw*24, split_rte=d["rte"], split_loss=split_loss,
                     lfp_loss=lfp_loss, split_host_heat=d["host_heat_kwh"],
                     orc_after_split=orc_kw*24*(1-min(1, d["host_heat_kwh"]/(Q*24)))))
R["site"] = [rnd(x) for x in site]

# cost per kWh of capacity. SOFC system $2400/kW (Applied Energy 2021 expert median, 250 kW).
cost = []
for hrs in (4, 10, 24, 100):
    for kwc in (841, 2400):
        cost.append(dict(hours=hrs, usd_kw=kwc, usd_kwh=kwc/hrs + 20.0))
R["cost"] = cost
json.dump(R, open(os.path.join(H, "results.json"), "w"))
print("done", round(time.time-t0, 1))
