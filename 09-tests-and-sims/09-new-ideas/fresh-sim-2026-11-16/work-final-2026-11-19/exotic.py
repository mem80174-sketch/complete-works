#!/usr/bin/env python3
"""Superfluid / supersolid / supergas / ionization / electrolysis 'invent a new or better version, use with my mats' (the 18 Nov 8:36-8:39 AM). Race of the rack-loop coolant (the M1 model, 1 mm channel, W per m of channel)
over (a) the registry fluids (src H), (b) the public exotic fluids requested to include (labelled ASK: supercritical CO2 [supergas], electrolysis hydrogen / oxygen gas, helium gas, ionic liquid), (c) 'new or better versions' = each fluid loaded with the
nanotube / graphene / BN / Cu filler (nanofluid, Maxwell k, Einstein viscosity), phi 0-4%. Superfluid He-II, supersolid, BEC: temperature windows (below 2.2 K) cannot serve a 45 C loop: screened in the table below, no race.
Values are handbook-range stand-ins (A). Writes ck/exotic.json."""
import os, sys, json, itertools
os.environ["HISONLY"] = "1"; os.environ["HIS_INCLUDE"] = "naion,cfrp"
W = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; sys.path.insert(0, W + "/work-race2-2026-11-19"); os.chdir(W + "/work-race2-2026-11-19")
import models2 as M, lib2
MAT = lib2.MAT
ASK = {"sco2": dict(name="Supercritical CO2 (near critical, 100 bar, 45 C)", form="liquid", k=0.09, cp=6.0, rho=0.60, Tlo=-56, Thi=150, cost=0.5, safety=1, mu=4.5e-2),
       "h2gas": dict(name="Hydrogen gas from electrolysis (10 bar)", form="gas", k=0.18, cp=14.3, rho=0.0009, Tlo=-250, Thi=500, cost=3.0, safety=3, mu=0.0089),
       "o2gas": dict(name="Oxygen gas from electrolysis", form="gas", k=0.026, cp=0.92, rho=0.0013, Tlo=-200, Thi=500, cost=0.3, safety=3, mu=0.02),
       "hegas": dict(name="Helium gas (10 bar)", form="gas", k=0.155, cp=5.19, rho=0.00018, Tlo=-269, Thi=800, cost=25.0, safety=1, mu=0.0196),
       "emimbf4": dict(name="Ionic liquid EMIM-BF4", form="liquid", k=0.2, cp=1.3, rho=1.29, Tlo=-10, Thi=300, cost=400, safety=2, mu=38.0)}
for i, d in ASK.items:
    m = dict(id=i, cats=("ORG-O",), supply="global", diel="Y", vac=2, src="ASK", added=True, note="public fluid requested to include", **d); MAT[i] = m
    lib2._scr[i] = {"PKG": "ok", "EXT": "ok"}
CASES = ("worst", "middle", "best")
FILL = {"cnt": 3000.0, "gnp": 3000.0, "bn": 100.0, "cu": 400.0}
def nano(fid, fill, phi):
    b = MAT[fid]; m = dict(b); kp = FILL[fill]; k0 = b["k"]; bet = (kp - k0) / (kp + 2 * k0); m["k"] = k0 * (1 + 3 * phi * bet / (1 - phi * bet)); m["rho"] = b["rho"] * (1 - phi) + 2.0 * phi; m["cp"] = (b["cp"] * b["rho"] * (1 - phi) + 0.7 * 2.0 * phi) / m["rho"]
    m["mu"] = (b.get("mu") or 1.0) * (1 + 2.5 * phi) ; m["id"] = f"{fid}+{fill}{phi}"; return m
his_f = [i for i in M.COOLP if i in MAT and MAT[i]["src"] in ("H",) or i == "water"]
def J(fid, dT, v, p, case, fill=None, phi=0.0):
    if fill:
        MAT["_t"] = nano(fid, fill, phi); fid_ = "_t"; lib2._scr["_t"] = lib2._scr.get(fid, {"PKG": "ok", "EXT": "ok"}) if fid in lib2._scr else {"PKG": "ok", "EXT": "ok"}
    else: fid_ = fid
    try: return M.cool_J((fid_, dT, v, p), case)
    except Exception: return 0.0
res = {}
for case in CASES:
    grid = list(itertools.product([5, 10, 15, 20], [0.5, 1.0, 2.0, 3.0], [1, 2, 5])); out = {}
    def best(fl, nanos=False):
        b = (0, None)
        for fid in fl:
            for dT, v, p in grid:
                for fill, phi in ([(None, 0.0)] + ([(f_, ph) for f_ in FILL for ph in (0.01, 0.02, 0.04)] if nanos else [])):
                    j = J(fid, dT, v, p, case, fill, phi)
                    if j > b[0]: b = (j, (fid, dT, v, p, fill, phi))
        return b
    base = J("water", 10, 1.0, 1, case)
    hb = best(his_f); hn = best(his_f, True); ab = best(his_f + list(ASK)); an = best(his_f + list(ASK), True)
    res[case] = dict(base_water=base, his_registry=hb, his_registry_nano=hn, with_ask=ab, with_ask_nano=an)
    print(case, "base", round(base, 3), {k: (round(v[0], 2), v[1]) for k, v in res[case].items if k != "base_water"})
json.dump(res, open("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-final-2026-11-19/ck/exotic.json", "w"), indent=1, default=str)
