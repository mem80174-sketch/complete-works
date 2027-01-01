"""NUCLEAR items (SEPARATE report, export-sensitive). Site-level / balance-of-plant / non-safety-side stand-ins only. NO core, fuel, enrichment, weapons or plant-control detail. All figures modeled (A)."""
from models2 import *
from models2 import _ok, _his_filter, HISONLY
NITEMS = {}
def nreg(id, label, unit, space, base, J, diag, pairs=()):
    if HISONLY: space = _his_filter(space, base)
    names = [n for n, _ in space]; vals = dict(space)
    for n, v in zip(names, base):
        if v not in vals[n]: vals[n] = [v] + list(vals[n])
    space = [(n, list(vals[n])) for n in names]
    NITEMS[id] = dict(id=id, group="nuclear", label=label, unit=unit, space=space, base=tuple(base), J=J, diag=diag, kinds={n: "cat" for n, vs in space if not all(isinstance(x, (int, float)) for x in vs)}, pairs=pairs, baseline_note="")
NC = {"worst": dict(real=0.80, copel=6.0, tn=30, perf=0.5), "middle": dict(real=0.65, copel=5.0, tn=22, perf=1.0), "best": dict(real=0.55, copel=4.0, tn=18, perf=1.1)}
def n1_core(mw, T, kind, tc, case):
    c = NC[case]; carnot = 1 - (273.15 + tc) / (273.15 + T); lost = mw * carnot * c["real"]
    if kind == "single": cop = 0.7 * (1 - 0.02 * max(tc - 35, 0)) if T >= 80 else 0.0
    elif kind == "double": cop = 1.2 * (1 - 0.02 * max(tc - 35, 0)) if T >= 150 else 0.0
    else: return dict(cool=0.0, lost=0.0, carnot=carnot)
    return dict(cool=mw * cop, lost=lost, carnot=carnot)
def n1_J(pt, case):
    r = n1_core(*pt, case); c = NC[case]; return r["cool"] / c["copel"] - r["lost"]
def n1_diag(pt, case):
    r = n1_core(*pt, case); return [("lost electric <= extracted heat x Carnot", r["lost"] <= pt[0] * r["carnot"] + 1e-9), ("cooling <= extracted heat x COP 1.2", r["cool"] <= pt[0] * 1.2 + 1e-9)]
nreg("N1-extraction-cooling", "Site steam extraction driving absorption cooling (site-level)", "net MWe-equivalent gained", [("MWt", [5, 10, 15, 20]), ("T_extract", [80, 90, 110, 130, 150]), ("chiller", ["single", "double", "electric"]), ("T_cond", [30, 35, 40])], (10, 90, "single", 35), n1_J, n1_diag, pairs=(("T_extract", "chiller"),))
def n2_core(mid, hrs, dtw, case):
    c = NC[case]; m = MAT[mid]; E = 10.0 * hrs                               # MWh thermal for a 10 MW peak
    lat = (m.get("Lh") or 0); Tm = m.get("Tm"); useful = lat if (Tm is not None and Tm <= 12) else 0
    ekj = m["rho"] * (m["cp"] * dtw + useful)                                   # kJ per litre
    vol = E * 3.6e6 / ekj / 1000.0                                              # m3
    loss = 0.01 * hrs / 6.0 * (1 + 0.5 * (m["k"] > 1)); cop_peak = c["copel"] * 0.8; cop_night = c["copel"] * 1.3
    return dict(E=E, vol=vol, loss=loss, ben=E * (1 / cop_peak - 1 / cop_night) * (1 - loss))
def n2_J(pt, case):
    mid, hrs, dtw = pt; m = MAT[mid]
    if m["safety"] >= 4 or m["Tlo"] > 5: return 0.0
    r = n2_core(mid, hrs, dtw, case); return r["ben"] / (r["vol"] / 100.0 + 0.5) * _ok(mid, "EXT")
def n2_diag(pt, case):
    r = n2_core(*pt, case); return [("stored energy = power x hours", abs(r["E"] - 10 * pt[1]) < 1e-9), ("night COP higher than peak COP (benefit > 0)", r["ben"] > 0)]
N2P = [i for i in ("ice", "water", "naac", "paraffin", "glycw", "seawater", "eicosane", "lauric", "[REDACTED media B]", "cacl2h", "glauber") if i in MAT]
nreg("N2-ice-store", "Ice / thermal store buffering a flat-running site against data-centre cooling peaks (10 MW peak)", "MWh-electric saved per volume penalty", [("store", N2P), ("hours", [2, 4, 6, 8]), ("dT_sensible", [5, 8, 10, 12])], ("ice", 6, 8), n2_J, n2_diag)
def n3_core(pts, h, hz, up, case):
    c = NC[case]; value = 80.0 * (up / 100.0) * 8000 * 60 / 1e6 * c["perf"]       # $M/yr
    feas = (h <= 2.5 * up) and (hz >= (20 if up >= 2 else 10)) and (pts >= (3000 if up >= 2 else 1000))
    frac = min(1.0, 0.2 / math.sqrt(h) * (c["tn"] / 22.0)); rate = pts * 16 * hz * frac / 1e6
    cost = rate * 0.02 + pts * 60 / 10 / 1e6
    return dict(value=value if feas else 0.0, rate=rate, cost=cost, feas=feas, frac=frac)
def n3_J(pt, case):
    r = n3_core(*pt, case); return r["value"] - r["cost"]
def n3_diag(pt, case):
    r = n3_core(*pt, case); return [("raw rate 16 Mb/s at 10k points, 100 Hz, 16 bit", abs(10000 * 16 * 100 / 1e6 - 16.0) < 1e-9), ("held rate <= raw rate", r["rate"] <= pt[0] * 16 * pt[2] / 1e6 + 1e-9)]
nreg("N3-fibre-sensing", "Radiation-tolerant fibre sensing with hold-until-change reporting (non-safety side, advisory)", "$M per year net (modeled)", [("points", [1000, 3000, 5000, 10000]), ("hold_pct", [1, 2, 5, 10]), ("hz", [10, 20, 50, 100]), ("conservatism_drop_pct", [1, 2, 3])], (10000, 5, 100, 2), n3_J, n3_diag, pairs=(("points", "hz"),))
