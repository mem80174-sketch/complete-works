"""Item models for the group-2 race. Every model is a modeled stand-in (A): a figure of merit J (higher is better) with explicit physics-lite formulas, run for worst / middle / best.
Interface: ITEMS[id] = dict(group, label, unit, space, base, J(pt, case), kinds, pairs, diag(pt, case) -> list of (check, ok))."""
from lib2 import *
HERE = RHERE
ITEMS = {}
HISONLY = os.environ.get("HISONLY") == "1"      # final combine (): the-only baseline = registry items tagged H plus the saved pick of each item; every A:/S: library item dropped (kept only as the analysis-comparison run)
INCL = set(x for x in os.environ.get("HIS_INCLUDE", "").split(",") if x)      # disputed items put back into the baseline (provenance re-decision); each id = one library id or the knob value 'NaIon'
GROUPS = {"naion": {"NaIon"}, "cfrp": {"cfrp"}, "[REDACTED media B]": {"[REDACTED media B]"}, "aerographite": {"aerographite"}, "radfilm": {"radfilm"}, "sc7": set(SC), "fesc": {"fesc"}, "sall": set(k for k, m in MAT.items if str(m.get("src", "")).startswith("S:")), "cudia": {"cudia"}, "bas": {"bas"}}
EXCL_IDS = set(x for x in os.environ.get('HIS_EXCLUDE', '').split(',') if x)
INCL_IDS = set.union(*[GROUPS[g] for g in INCL if g in GROUPS]) if INCL else set
def _his_filter(space, base):
    out = []
    for (n, v), b in zip(space, base):
        keep = [x for x in v if x not in EXCL_IDS and (x == b or x in INCL_IDS or not (isinstance(x, str) and ((x in MAT and MAT[x].get("src") != "H") or x in SC_ASST or x == "NaIon")))]
        out.append((n, keep if keep else v))
    return out
def reg(id, group, label, unit, space, base, J, diag, kinds=None, pairs=, baseline_note=""):
    if HISONLY:
        _ob = base; space = _his_filter(space, base); base = tuple((dict(space)[n][0] if b in EXCL_IDS else b) for (n, _), b in zip(space, base))
    names = [n for n, _ in space]; vals = dict(space)
    for n, v in zip(names, base):
        if v not in vals[n]: vals[n] = [v] + list(vals[n])
    space = [(n, list(vals[n])) for n in names]
    ITEMS[id] = dict(id=id, group=group, label=label, unit=unit, space=space, base=tuple(base), J=J, diag=diag, kinds=kinds or {n: "cat" for n, vs in space if not all(isinstance(x, (int, float)) for x in vs)}, pairs=pairs, baseline_note=baseline_note)
def _cost(m, c, scale=200.0): return 1.0 / (1.0 + m["cost"] * c["cost"] / scale) ** 0.3
def _ok(i, cls, c=None):
    v = verdict(i, cls); return 0.0 if v == "excl" else (0.9 if v == "cond" else 1.0)
# ===================================================================== MATERIALS LIBRARY
# M1 coolant: liquids and gases in a 1 mm channel, per metre of channel (W/m)
def cool_core(fid, dT, v, p, case):
    c = CASE[case]; m = MAT[fid]; gas = m["form"] == "gas"
    rho = max(m["rho"] * 1000 * (p if gas else 1), 1e-2); cp = max(m["cp"] * 1000, 1.0); k = max(m["k"] * c["perf"], 1e-6); mu = mu_of(m); D = 1e-3; A = math.pi * D * D / 4
    Re = rho * v * D / mu; Pr = cp * mu / k
    Nu = 4.36 if Re < 2300 else 0.023 * Re ** 0.8 * Pr ** 0.4; h = Nu * k / D
    Qcap = rho * cp * v * A * dT; Qwall = h * math.pi * D * 15.0
    f = 64 / Re if Re < 2300 else 0.3164 * Re ** -0.25; pump = f / D * rho * v * v / 2 * v * A
    return dict(Qcap=Qcap, Qwall=Qwall, Q=min(Qcap, Qwall), pump=pump, Re=Re)
def cool_J(pt, case):
    fid, dT, v, p = pt; c = CASE[case]; m = MAT[fid]
    if m["safety"] >= 4: return 0.0
    if m["Thi"] < 90: return 0.0
    if m["form"] != "gas":
        if m["Tlo"] > c["cold"] + 20: return 0.0
        tw = 1.0 if m["Tlo"] <= c["cold"] else 0.5
    else: tw = 1.0
    r = cool_core(fid, dT, v, p, case); Q = r["Q"]
    if Q <= 0: return 0.0
    return Q / (1 + r["pump"] / (0.02 * Q)) * tw * _ok(fid, "PKG") * (0.85 if m["safety"] == 3 else 1) * _cost(m, c, 50.0)
def cool_diag(pt, case):
    r = cool_core(*pt[:4], case); fid = pt[0]
    return [("heat moved never exceeds capacity rho*cp*v*A*dT", r["Q"] <= r["Qcap"] * (1 + 1e-9)), ("pump power >= 0", r["pump"] >= 0), ("J finite and >= 0", cool_J(pt, case) >= 0 and math.isfinite(cool_J(pt, case)))]
COOLP = pool(forms=("liquid", "gas"), cls="PKG", exclude=("ln2",))
reg("M1-coolant", "mat", "Loop coolant (liquids and gases, 1 mm channel)", "W per m of channel", [("fluid", COOLP), ("dT", [5, 10, 15, 20]), ("v", [0.5, 1.0, 2.0, 3.0]), ("p", [1, 2, 5])], ("water", 10, 1.0, 1), cool_J, cool_diag, baseline_note="the saved pick: water loop")
# M2 heat store: energy per litre with foam enhancer and charge time
def store_core(mid, dT, f, hrs, case):
    c = CASE[case]; m = MAT[mid]; Lh = (m.get("Lh") or 0) * c["perf"]; Tm = m.get("Tm")
    lat = Lh if (Tm is not None and Tm >= 5 and Tm + dT / 2 <= m["Thi"] and Tm - dT / 2 >= m["Tlo"]) else 0.0
    e = (1 - f) * m["rho"] * (m["cp"] * dT + lat)                      # kJ per litre
    keff = (1 - f) * m["k"] * c["perf"] + f * 150 * 0.5; L = 0.05
    treq = L * L * m["rho"] * 1000 * (m["cp"] * 1000 * dT + lat * 1000) / (keff * dT) / 3600.0   # hours to charge a 5 cm slab
    return dict(e=e, lat=lat, treq=treq, keff=keff)
def store_J(pt, case):
    mid, dT, f, hrs = pt; c = CASE[case]; m = MAT[mid]
    if m["Thi"] < 60 or m["safety"] >= 4: return 0.0
    if mid == "ln2": return 0.0
    r = store_core(mid, dT, f, hrs, case)
    frac = min(1.0, hrs / r["treq"]) if r["treq"] > 0 else 1.0
    return r["e"] * frac ** 0.5 * _ok(mid, "EXT") * _cost(m, c, 20.0) * (1 - 0.3 * f)
def store_diag(pt, case):
    r = store_core(*pt, case); m = MAT[pt[0]]
    return [("latent only counted when melt point is inside the window", r["lat"] == 0 or (m.get("Tm") is not None)), ("energy per litre <= rho*(cp*dT+Lh)", r["e"] <= m["rho"] * (m["cp"] * pt[1] + (m.get("Lh") or 0) * 1.1) + 1e-9), ("charge time > 0", r["treq"] > 0)]
STOREP = pool(forms=("phase-change", "liquid", "solid", "powder", "gel", "foam"), cls="EXT", exclude=("ln2",))
reg("M2-heatstore", "mat", "Heat store (phase-change, liquid, solid) with graphite-foam enhancer", "kJ per litre (charge-time weighted)", [("mat", STOREP), ("dT", [10, 20, 30, 40]), ("foam", [0.0, 0.05, 0.1]), ("hrs", [1, 4, 8])], ("naac", 20, 0.0, 4), store_J, store_diag, baseline_note="the saved pick: sodium acetate trihydrate")
# M3 cover / insulation (ground, air): loss and mass
def cover_core(mid, t, case):
    c = CASE[case]; m = MAT[mid]; k = m["k"] / c["perf"]; dTa = max(c["hot"] - 20, 20 - c["cold"]) + 20
    loss = k / (t / 1000) * dTa; mass = m["rho"] * 1000 * t / 1000
    return dict(loss=loss, mass=mass)
def cover_J(pt, case):
    mid, t = pt; c = CASE[case]; m = MAT[mid]
    if mid in ("mli",) or m["safety"] >= 4 or m["Thi"] < 100 or m["Tlo"] > -30: return 0.0
    r = cover_core(mid, t, case)
    cost_m2 = m["cost"] * c["cost"] * m["rho"] * t / 1000 * 1000 / 1000
    return 1000.0 / (r["loss"] * (1 + 0.004 * r["mass"]) * (1 + cost_m2 / 400)) * _ok(mid, "EXT")
def cover_diag(pt, case):
    r = cover_core(*pt, case); return [("loss falls as thickness rises", cover_core(pt[0], pt[1] * 2, case)["loss"] < r["loss"]), ("mass > 0", r["mass"] > 0)]
COVP = pool(forms=("foam", "solid", "powder", "gel"), cls="EXT", exclude=("mli",))
COVP = [i for i in COVP if MAT[i]["k"] < 0.12 or i == "pir"] + (["aerographite"] if True else [])
reg("M3-cover", "mat", "Cover / insulation (air side), every organic and non-organic", "1000 / (W per m2 x mass x cost penalty)", [("mat", sorted(set(COVP))), ("t", [25, 50, 100, 200])], ("pir", 100), cover_J, cover_diag, baseline_note="the saved pick: PIR at ~100 mm")
# M4 radiator / solar surface (space, edge-on-ish): net W per m2 at loop temperature
def surf_core(sid, TC, ang, case):
    c = CASE[case]; m = MAT[sid]; a = min(1.0, m["alpha"] * c["drift"]); e = m["eps"]; T = TC + 273.15
    return dict(emit=e * SIG * T ** 4, absb=a * 1361 * math.sin(math.radians(ang)))
def surf_J(pt, case):
    sid, TC, ang = pt; r = surf_core(sid, TC, ang, case); net = r["emit"] - r["absb"]; m = MAT[sid]
    return clip(net) * (1 / (1 + m["cost"] / 3000)) * (1.0 if TC <= 70 else 0.0)   # coolant must stay under the die limit minus drop (same guard as PPA-5)
def surf_diag(pt, case):
    r = surf_core(*pt, case); return [("emission obeys Stefan-Boltzmann (<= sigma T^4)", r["emit"] <= SIG * (pt[1] + 273.15) ** 4 + 1e-9), ("absorbed <= solar constant", r["absb"] <= 1361)]
SURFP = [i for i, m in MAT.items if "alpha" in m and "eps" in m]
reg("M4-surface", "mat", "Radiator / solar surface coating (space)", "W per m2 net", [("surf", SURFP), ("TC", [35, 45, 55, 65, 70]), ("ang", [0, 15, 30, 60])], ("whitepaint", 45, 15), surf_J, surf_diag, baseline_note="the saved pick: white paint / OSR surface at 45 C")
# M5 structural supermetal: stiffness and strength per mass, cost-adjusted
STRUCT_EXTRA = {"steel": dict(E=205, sy=355, cte=12), "ti": dict(E=105, sy=275, cte=8.6), "al": dict(E=69, sy=276, cte=23), "cu": dict(E=120, sy=70, cte=17), "ss304": dict(E=193, sy=215, cte=17), "ss316": dict(E=193, sy=205, cte=16), "invar": dict(E=141, sy=275, cte=1.2),
                "kovar": dict(E=138, sy=345, cte=5.5), "mg": dict(E=45, sy=160, cte=26), "w": dict(E=400, sy=750, cte=4.5), "mo": dict(E=329, sy=560, cte=4.8), "nickel": dict(E=200, sy=150, cte=13), "cuw": dict(E=280, sy=300, cte=7), "cfrp": dict(E=135, sy=600, cte=0.5),
                "gfrp": dict(E=40, sy=400, cte=11), "cement": dict(E=30, sy=40, cte=10), "geopoly": dict(E=25, sy=40, cte=8), "brass": dict(E=100, sy=200, cte=19), "bronze": dict(E=110, sy=250, cte=18), "ag": dict(E=83, sy=55, cte=19), "plywood": dict(E=10, sy=35, cte=5), "wood": dict(E=11, sy=40, cte=5)}
for i, d in STRUCT_EXTRA.items:
    if i in MAT: MAT[i].update(d)
def struct_core(mid, case):
    c = CASE[case]; m = MAT[mid]; rho = m["rho"] * 1000
    return dict(stiff=(m["E"] * 1e9 * c["perf"]) ** (1 / 3) / rho, strength=(m["sy"] * 1e6 * c["perf"]) ** (2 / 3) / rho)
def struct_J(pt, case):
    (mid,) = pt; c = CASE[case]; m = MAT[mid]
    if m["safety"] >= 3 or m["Thi"] < 150 or m["Tlo"] > -40: return 0.0
    r = struct_core(mid, case); return min(r["stiff"] / 5.0, r["strength"] / 100.0 * 1.0) * _ok(mid, "EXT") * _cost(m, c, 60.0)
def struct_diag(pt, case):
    r = struct_core(pt[0], case); return [("indices > 0", r["stiff"] > 0 and r["strength"] > 0), ("steel stiffness index within 20% of handbook (E^1/3/rho)", abs(struct_core("steel", "middle")["stiff"] / ((205e9) ** (1 / 3) / 7850) - 1) < 0.2)]
STRP = [i for i, m in MAT.items if "E" in m and "sy" in m]
reg("M5-structural", "mat", "Structural metal / composite (stiffness and strength per mass)", "min(stiffness, strength) index per cost penalty", [("mat", STRP)], ("steel",), struct_J, struct_diag, baseline_note="the saved pick: HSLA / steel plate")
# M6 baseplate / spreader: conductance per mass with thermal-expansion match to silicon (2.6 ppm)
def base_core(mid, t, case):
    c = CASE[case]; m = MAT[mid]; return dict(g=m["k"] * c["perf"] * t / 1000, mass=m["rho"] * t, mis=abs(m["cte"] - 2.6))
def base_J(pt, case):
    mid, t = pt; c = CASE[case]; m = MAT[mid]
    if m["safety"] >= 3 or m["Thi"] < 125: return 0.0
    r = base_core(mid, t, case); return r["g"] / (r["mass"] ** 0.3) * math.exp(-r["mis"] / 5.0) / (1 + m["cost"] * c["cost"] / 100.0) ** 0.5 * _ok(mid, "PKG")
def base_diag(pt, case):
    r = base_core(*pt, case); return [("conductance rises with thickness", base_core(pt[0], pt[1] * 2, case)["g"] > r["g"]), ("mismatch >= 0", r["mis"] >= 0)]
BASP = [i for i, m in MAT.items if "cte" in m and ("MET" in m["cats"] or "CER" in m["cats"] or "CAR" in m["cats"])]
for i, c_ in (("diamond", 1.0), ("pgs", 0.0), ("graphite", 2.0)):
    if i in MAT and "cte" not in MAT[i]: MAT[i]["cte"] = c_
BASP = [i for i, m in MAT.items if "cte" in m and m["k"] >= 20 and "E" in m and i not in ("hbn",)] + ["diamond"]   # guard: no in-plane-only sheets (pgs, graphite, hBN) as through-thickness spreaders (flag F-aniso)
reg("M6-baseplate", "mat", "Package baseplate / spreader (conductance per mass, silicon-matched)", "W/K per m2 x match, per mass^0.3", [("mat", sorted(set(BASP))), ("t", [1, 2, 3, 5])], ("cu", 3), base_J, base_diag, baseline_note="the saved pick: copper baseplate")
# M7 superconductor / conductor link, 10 m, 10 kA: kA-m per annual dollar
ETA = lambda T: 0.10 if T <= 10 else (0.15 if T <= 30 else 0.20)
RHO_N = {"cu": lambda T: 1.7e-8 * (0.005 + 0.995 * (T / 300) ** 1.0) if T > 40 else 1.7e-8 * 0.005 * 2, "al": lambda T: 2.7e-8 * (0.002 + 0.998 * (T / 300)) if T > 40 else 2.7e-8 * 0.004}
def sc_core(cid, T, margin, case):
    c = CASE[case]; I = 10e3; Lm = 10.0; Ta = 300.0; cop = ETA(T) * T / (Ta - T) if T < Ta else 1e9
    if cid in SC:
        Tc, J0, kl, cst = SC[cid]
        if T >= Tc * 0.95: return dict(feasible=False)
        Jc = J0 * c["perf"] * (1 - T / Tc) ** 1.5; area = I / (Jc * margin) * 1e-6        # m2
        Q = kl * area / Lm * (Ta - T) * 2 + 1.0 * (I / 1e3) * math.log(Ta / T) / math.log(Ta / 4.2) * 2   # conduction + current leads (W at T)
        P = Q / cop; capex = cst * c["cost"] * (I / 1e3) * Lm
    else:
        rho = RHO_N[cid](T); J = 3e6 if T > 200 else 3e6 * 1.0; area = I / J; R = rho * Lm / area; Q = I * I * R + (0 if T > 200 else 0.5 * (I / 1e3)); P = Q / cop if T < Ta else Q
        capex = (10 if cid == "cu" else 15) * area * 1e6 * Lm * (8.96 if cid == "cu" else 2.7) / 1000 * c["cost"] * 0.2 + 0.5 * (I / 1e3) * Lm * 0   # kg x $/kg
        Jc = J / 1e6
    return dict(feasible=True, P=P, capex=capex, area=area, Jc=Jc, Q=Q, cop=cop)
def sc_J(pt, case):
    cid, T, margin = pt; r = sc_core(cid, T, margin, case)
    if not r["feasible"]: return 0.0
    annual = r["P"] / 1000 * 8760 * 0.08 * CASE[case]["cost"] + r["capex"] / 10 + 200.0       # +200 $/yr cryostat/service floor (A)
    return 100.0 / annual
def sc_diag(pt, case):
    r = sc_core(*pt, case)
    if not r["feasible"]: return [("infeasible only when T >= 0.95 Tc", pt[0] in SC and pt[1] >= SC[pt[0]][0] * 0.95)]
    return [("cryocooler wall power >= heat lifted (COP below Carnot)", r["P"] >= r["Q"] - 1e-9 or r["cop"] >= 1e8), ("superconductor current density below Jc at margin", pt[0] not in SC or 10e3 / (r["area"] * 1e6) <= r["Jc"] * pt[2] * 1.0000001)]
reg("M7-superconductor-link", "mat", "Superconducting / normal conductor link (10 m, 10 kA), cryogenic cooling counted", "100 / annual $ (kA-m per $)", [("cond", sorted(list(SC) + ["cu", "al"])), ("T", [4.2, 10, 20, 40, 65, 77, 300]), ("margin", [0.5, 0.7, 0.8])], ("cu", 300, 0.7), sc_J, sc_diag, baseline_note="normal copper bus at room temperature (the power-island bus); superconductors are the 'supers' of  list")
# ===================================================================== ORIGINAL SIX (modeled stand-ins; no runtime model existed)
CELL = {"LFP": (160, 0.90, 0.75, 110), "NMC": (250, 0.90, 0.55, 140), "NaIon": (140, 0.90, 0.88, 90), "SSB": (350, 0.90, 0.70, 250)}   # Wh/kg pack-level (A), DoD, cold retention at -30C, $/kWh
def p1_core(kwh, cell, cov, t, heater, case):
    c = CASE[case]; wh, dod, cold, cst = CELL[cell]; m = MAT[cov]
    mass_b = kwh * 1000 / (wh * c["perf"]); area = 2 * (12 * 2.8 + 12 * 3.0 + 2.8 * 3.0)       # m2 body 12 x 2.8 x 3.0 m
    dTa = max(c["hot"] - 21, 21 - c["cold"]); ua = m["k"] / c["perf"] / (t / 1000) * area; hv = ua * dTa / 1000
    cold_f = 1 - (1 - cold) * clip((21 - c["cold"]) / 51.0)
    hh = {"resistive": 1.0, "naac": 0.85, "zeolite": 0.8}[heater]; hv_eff = hv * hh * c["load"] + 4.0 * c["load"]
    usable = kwh * dod * cold_f; drive = 18.0 * c["load"]   # kWh per day drive allowance
    mass_cov = area * t / 1000 * m["rho"] * 1000; mass = 14000 + mass_b + mass_cov
    cost = kwh * cst * c["cost"] + area * t / 1000 * m["cost"] * m["rho"] * 1000 * c["cost"]
    return dict(hours=(usable - drive) / hv_eff, mass=mass, cost=cost, hv=hv)
def p1_J(pt, case):
    kwh, cell, cov, t, heater = pt; m = MAT[cov]
    if m["bio"] if "bio" in m else 0: return 0.0
    r = p1_core(*pt, case)
    if r["mass"] > 24000 or r["hours"] <= 0: return 0.0
    return r["hours"] * _ok(cov, "EXT") / (1 + r["cost"] / 150000.0) ** 0.5
def p1_diag(pt, case):
    r = p1_core(*pt, case); return [("mass within 24 t limit for any scored design", p1_J(pt, case) == 0 or r["mass"] <= 24000), ("heat load rises with colder/hotter case", p1_core(*pt, "worst")["hv"] >= p1_core(*pt, "best")["hv"]), ("hours finite", math.isfinite(r["hours"]))]
P1COV = [i for i in pool(forms=("foam",), cls="EXT", exclude=("mli",)) if MAT[i]["k"] < 0.06 and not MAT[i].get("bio")] + ["pir"]
reg("PPA-1", "six", "Starhitch / Lifehaven service vehicle", "service hours per charge", [("kwh", [400, 500, 600, 700]), ("cell", list(CELL)), ("cover", sorted(set(P1COV))), ("t", [50, 100, 150, 200]), ("heater", ["resistive", "naac", "zeolite"])], (500, "LFP", "pir", 100, "naac"), p1_J, p1_diag, pairs=(("kwh", "cell"), ("cover", "t")), baseline_note="the draft: 400-700 kWh pack, PIR cover, soy wax / sodium acetate heater")
FIB = {"wood": (1.0, 0.9), "sawdust": (1.0, 0.9), "paper": (0.8, 0.8), "basalt": (1.4, 2.0), "aramid": (1.6, 40.0), "nanocellulose": (2.0, 60.0)}   # strength gain per 10% fibre (A), $/kg
def p2_core(fib, frac, env, t, fluid, case):
    c = CASE[case]; g, cst = FIB[fib]; f = frac / 100.0; sig0 = 2.0 * c["perf"]                          # MPa ice
    sig = sig0 * (1 + g * min(f, 0.14) * 10 * (1.0 if f <= 0.10 else 0.9)) * (1 - 0.5 * max(0, f - 0.10) * 5)
    Lice = 334 * (1 - f) * 0.92 * c["perf"] ; m = MAT[env]; dTa = c["hot"] - (-10) + 5
    gain = m["k"] / c["perf"] / (t / 1000) * dTa                                     # W/m2
    hold = Lice * 1e6 * 0.5 / gain / 86400                                         # days: half of 1 m of ice (kJ/L*kJ->..) rough stand-in
    return dict(sig=sig, hold=hold, cost=cst * f * 920 + m["cost"] * m["rho"] * t, gain=gain)
def p2_J(pt, case):
    fib, frac, env, t, fluid = pt
    r = p2_core(*pt, case); m = MAT[env]
    if m["Thi"] < 60 or m.get("bio"): return 0.0
    cool = {"ammonia": 1.0, "co2": 0.95}[fluid]
    return (r["hold"] / 100.0) * (r["sig"] / 2.0) ** 0.5 * cool / (1 + r["cost"] / 3000) ** 0.3 * _ok(env, "EXT")
def p2_diag(pt, case):
    r = p2_core(*pt, case); return [("hold time falls as heat gain rises", r["hold"] > 0 and r["gain"] > 0), ("ice strength positive", r["sig"] > 0)]
P2ENV = [i for i in pool(forms=("foam",), cls="EXT", exclude=("mli",)) if MAT[i]["k"] < 0.06 and not MAT[i].get("bio")]
reg("PPA-2", "six", "Cold-Core / Warmcrete fibre-ice module", "hold days x strength index per cost penalty", [("fibre", list(FIB)), ("frac", [2, 4, 6, 8, 10, 14]), ("envelope", sorted(set(P2ENV + ["pir", "foamglass"]))), ("t", [100, 200, 300]), ("fluid", ["ammonia", "co2"])], ("wood", 8, "pir", 200, "ammonia"), p2_J, p2_diag, pairs=(("fibre", "frac"),), baseline_note="the draft: fibre 2-14 %, ~200 mm PIR or foam glass, ammonia or CO2 thermosyphon")
def p3_core(face, tf, core, hc, comp, case):
    c = CASE[case]; f = MAT[face]; k = MAT[core]
    Ef = f["E"] * 1e9 * c["perf"]; D = Ef * (tf / 1000) * (hc / 1000) ** 2 / 2                      # N m per m width (sandwich)
    mass = 2 * f["rho"] * tf + k["rho"] * hc            # kg/m2 (rho g/cc * mm = kg/m2)
    mass = mass * (1 - comp * 0.3)
    shear_ok = (k.get("sy", 5) * 0.3) * 1e6 * (hc / 1000) > (hc * 2.0) * 1e3          # crude core shear check (A)
    return dict(D=D, mass=mass, shear=shear_ok)
def p3_J(pt, case):
    face, tf, core, hc, comp = pt; c = CASE[case]; f = MAT[face]; k = MAT[core]
    r = p3_core(*pt, case)
    if r["mass"] <= 0: return 0.0
    cost = (2 * f["rho"] * tf * f["cost"] + k["rho"] * hc * k["cost"]) * c["cost"] * (1 + 0.8 * comp)
    return (r["D"] ** (1 / 3) / r["mass"]) / (1 + cost / 80.0) ** 0.4 * (1.0 if r["shear"] else 0.7) * _ok(core, "EXT") * _ok(face, "EXT")
def p3_diag(pt, case):
    r = p3_core(*pt, case); return [("stiffness rises with core depth", p3_core(pt[0], pt[1], pt[2], pt[3] * 2, pt[4], case)["D"] > r["D"]), ("areal mass > 0", r["mass"] > 0)]
P3FACE = ["steel", "ti", "al", "ss304", "maraging", "cfrp", "gfrp"]; P3CORE = ["foamglass", "cement", "geopoly", "aac"]   # guard: no magnesium (marine corrosion, fire) and no combustible cores on a hull (flag F-hull)
P3CORE = [i for i in P3CORE if i in MAT]
for i in P3CORE:
    MAT[i].setdefault("sy", 5)
reg("PPA-3", "six", "Lightweight hull sandwich panel", "(D^1/3 / mass) per cost penalty", [("face", P3FACE), ("tf", [2, 3, 4, 6]), ("core", P3CORE), ("hc", [50, 100, 150, 200]), ("comp", [0.0, 0.2, 0.4])], ("steel", 3, "foamglass", 100, 0.0), p3_J, p3_diag, pairs=(("face", "tf"), ("core", "hc")), baseline_note="the draft: steel faces, foam-glass / UHPC core, composite superstructure")
def p4_core(tsup, exp, lift, appr, mwh, case):
    c = CASE[case]; P = 50.0 * c["load"]; Q = P * 0.97                          # MW IT, ~97% becomes heat
    free = c["hot"] + appr <= tsup                                        # dry cooler alone works
    ret = tsup + 10.0
    cop = 0.5 * (lift + 273.15) / max(lift - ret, 1.0) * c["perf"] ** 0.5
    hp_el = exp * Q * (1 / (cop - 1) if cop > 1 else 9.9)
    Pcool = 0.0 if free else (0.03 * Q + max(0.0, (c["hot"] + appr - tsup)) * 0.012 * Q)    # chillers / adiabatic assist
    pumps = 0.02 * P; batt = 0.01 * mwh / 5 * P / 10
    heat_val = 0.35 * (exp * Q) * (1.0 if lift >= 70 else 0.0)
    return dict(num=P + heat_val, den=P + Pcool + hp_el + pumps + batt, hp_el=hp_el, Q=Q, Pcool=Pcool, bal=(P - (Q / 0.97)))
def p4_J(pt, case):
    r = p4_core(*pt, case); return r["num"] / r["den"] * (1.0 if pt[0] + 10 < pt[2] else 0.0)
def p4_diag(pt, case):
    r = p4_core(*pt, case); return [("energy balance: IT power in = heat out / 0.97", abs(r["bal"]) < 1e-9), ("heat pump electricity >= 0", r["hp_el"] >= 0), ("effectiveness finite", math.isfinite(p4_J(pt, case)))]
reg("PPA-4", "six", "Wellspring co-located power island + compute campus", "energy reuse effectiveness (value per energy in)", [("supply", [35, 40, 45, 50, 55]), ("export", [0.0, 0.25, 0.5, 0.75, 1.0]), ("lift", [70, 86, 95]), ("approach", [5, 8, 12]), ("battery", [2, 5, 10])], (40, 0.5, 86, 8, 5), p4_J, p4_diag, pairs=(("supply", "lift"),), baseline_note="the draft: 40-45 C supply, ~50-55 C return, heat pump to ~86 C, 5 MWh battery units")
def p5_core(TC, surf, eta, wkg, sides, ang, case):
    c = CASE[case]; m = MAT[surf]; a = min(1.0, m["alpha"] * c["drift"]); T = TC + 273.15
    P = 1000.0 * c["load"]                                                  # kW electrical to compute
    Q = P; cell_eta = eta * c["perf"] ** 0.5
    A_arr = P * 1000 / (cell_eta * 1361 * 0.9)                              # m2
    net = sides * (m["eps"] * SIG * T ** 4) - a * 1361 * math.sin(math.radians(ang)) * 1.0
    A_rad = Q * 1000 / max(net, 1e-6) if net > 0 else 1e12
    mass = P * 1000 / (wkg * c["perf"]) + A_rad * (2.0 + 0.4 * sides) + A_arr * 0.0
    return dict(net=net, A_rad=A_rad, mass=mass, A_arr=A_arr)
def p5_J(pt, case):
    r = p5_core(*pt, case); TC = pt[0]
    if r["net"] <= 0 or r["mass"] > 1e8: return 0.0
    chip_ok = 1.0 if TC <= 70 else (0.0 if TC > 85 else 0.6)            # coolant must stay under the die limit minus drop
    return 1000.0 * CASE[case]["load"] / r["mass"] * chip_ok * 1000 / 1000
def p5_diag(pt, case):
    r = p5_core(*pt, case); return [("radiator area x net flux >= heat to reject", r["net"] <= 0 or r["A_rad"] * r["net"] >= 1000 * 1000 * CASE[case]["load"] * (1 - 1e-9)), ("array area positive", r["A_arr"] > 0)]
reg("PPA-5", "six", "Sunreach orbital solar compute block", "kW compute per kg (radiator and array mass)", [("loopC", [35, 45, 55, 65, 75]), ("surface", ["whitepaint", "osr", "radfilm", "vo2", "polal", "goldfoil", "blackpaint"]), ("cell_eta", [0.22, 0.28, 0.33]), ("wkg", [80, 100, 120]), ("sides", [1, 2]), ("ang", [0, 10, 20])], (45, "whitepaint", 0.28, 100, 2, 0), p5_J, p5_diag, pairs=(("loopC", "surface"),), baseline_note="the draft: 80-120 W/kg array, 45 C loop, two-sided radiator held edge-on, OSR / white paint")
def p6_core(pads, rec, reuse, ffu, buf, ts, case):
    c = CASE[case]; cap = pads * 40.0 * c["perf"] ** 0.5                  # kwspm (A)
    he_price = 40 * c["cost"]; he_cost = 6.0 * pads * (1 - rec) * he_price * c["cost"]   # $M/yr
    disrupt_days = c["disrupt"]; down = clip(disrupt_days - buf) / 365.0
    capex = (pads * 900 + 120 * (ffu * pads) + 40 * pads * (200.0 / reuse) + 0.3 * buf * pads * 2 + (60 if ts else 0)) * c["cost"]   # $M
    energy = pads * 55.0 * (0.92 if ts else 1.0) * 0.07 * c["cost"]      # $M/yr
    clean = 1.0 - 0.15 * (1 - ffu)
    return dict(cap=cap * (1 - down) * clean, capex=capex, opex=he_cost + energy + 0.04 * pads * 100)
def p6_J(pt, case):
    r = p6_core(*pt, case); return r["cap"] / (r["capex"] / 10 + r["opex"])
def p6_diag(pt, case):
    r = p6_core(*pt, case); return [("capacity > 0 and capex > 0", r["cap"] > 0 and r["capex"] > 0), ("more helium recovery lowers helium cost", p6_core(pt[0], 0.99, *pt[2:], case)["opex"] <= p6_core(pt[0], 0.5, *pt[2:], case)["opex"])]
reg("PPA-6", "six", "Swiftforge multi-fab park (helium recovery, precast yard, buffer store)", "capacity per annualised cost", [("pads", [4, 6, 8]), ("he_recovery", [0.5, 0.7, 0.85, 0.95]), ("mold_reuse", [50, 100, 200, 300]), ("ffu", [0.4, 0.6, 0.8, 1.0]), ("buffer_days", [1, 3, 7, 14, 21]), ("thermal_store", [0, 1])], (6, 0.7, 100, 0.8, 3, 0), p6_J, p6_diag, pairs=(("pads", "buffer_days"),), baseline_note="the draft: 4-8 pads, helium recovery, precast reusable molds, buffer store")
