#!/usr/bin/env python3
"""Pockets of gas / fluid as a knob (: air pockets of any size / shape, connected or not, carried in light containers and released, e.g. in vacuum past
engines / nozzles) and the working-substance sweep (: "").
First-order physics with stated assumptions, worst / middle / best. Uses: (1) cold-gas / released-mass thrust in vacuum, (2) heat sink (sensible + latent,
evaporation / sublimation in vacuum), (3) film / boundary injection near a nozzle or hot wall, (4) insulation filler, (5) buoyancy / void filler,
(6) mass storage per container mass, (7) heat storage. Pocket geometry knob: one big pocket vs many small (connected or not): tank-mass and failure trades.
Substances: public gases / liquids and the media. The media (TS-M-family pastes / fluids, [REDACTED media B] heat store) results are written ONLY to the private trade-secrets folder."""
import json, math, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TS = "/workspace/legal/trade-secrets-private"; CS = ["worst", "mid", "best"]; R = 8.314; g0 = 9.80665
# public substances: M kg/mol, gamma, cp kJ/kgK, latent kJ/kg (boil/evap or sublimation in vacuum), stored density kg/m3 (as stored), k W/mK (as filler), storage: gas (compressed) or liquid (self-pressurised / bag)
PUB = {
 "air": dict(M=0.029, g=1.40, cp=1.0, L=0, rho_liq=None, k=0.026, phase="gas"),
 "nitrogen": dict(M=0.028, g=1.40, cp=1.04, L=0, rho_liq=None, k=0.026, phase="gas"),
 "helium": dict(M=0.004, g=1.66, cp=5.19, L=0, rho_liq=None, k=0.15, phase="gas"),
 "hydrogen": dict(M=0.002, g=1.41, cp=14.3, L=0, rho_liq=None, k=0.18, phase="gas"),
 "argon": dict(M=0.040, g=1.67, cp=0.52, L=0, rho_liq=None, k=0.018, phase="gas"),
 "krypton": dict(M=0.084, g=1.67, cp=0.25, L=0, rho_liq=None, k=0.0095, phase="gas"),
 "xenon": dict(M=0.131, g=1.66, cp=0.16, L=0, rho_liq=None, k=0.0055, phase="gas"),
 "CO2 (liquid, self-pressurised)": dict(M=0.044, g=1.29, cp=0.85, L=350, rho_liq=770, k=0.016, phase="liquid-vapour"),
 "ammonia (liquid)": dict(M=0.017, g=1.31, cp=2.1, L=1370, rho_liq=680, k=0.025, phase="liquid-vapour"),
 "propane (liquid)": dict(M=0.044, g=1.13, cp=1.7, L=430, rho_liq=500, k=0.018, phase="liquid-vapour"),
 "water": dict(M=0.018, g=1.33, cp=4.18, L=2257, rho_liq=1000, k=0.60, phase="liquid"),
 "water ice (sublimation in vacuum)": dict(M=0.018, g=1.33, cp=2.1, L=2830, rho_liq=917, k=2.2, phase="solid"),
 "vacuum (empty pocket)": dict(M=None, g=None, cp=0, L=0, rho_liq=None, k=0.0, phase="vacuum"),
 # solids (: any state)
 "dry ice (solid CO2, sublimes)": dict(M=0.044, g=1.29, cp=0.85, L=571, rho_liq=1560, k=0.2, phase="solid"),
 "camphor / naphthalene (subliming solid)": dict(M=0.128, g=1.1, cp=1.3, L=520, rho_liq=1150, k=0.3, phase="solid"),
 "iron / steel shot (inert solid ballast)": dict(M=None, g=None, cp=0.45, L=0, rho_liq=7800, k=50, phase="inert-solid"),
 "silica aerogel (solid filler)": dict(M=None, g=None, cp=1.0, L=0, rho_liq=100, k=0.015, phase="inert-solid"),
 # phase-change combos
 "ice slurry (water + ice)": dict(M=0.018, g=1.33, cp=4.18, L=2257 + 167, rho_liq=970, k=0.6, phase="liquid"),
 "paraffin wax (PCM)": dict(M=None, g=None, cp=2.1, L=200, rho_liq=850, k=0.25, phase="pcm", Tm=50),
 "gallium (metal PCM)": dict(M=None, g=None, cp=0.37, L=80, rho_liq=5900, k=30, phase="pcm", Tm=30),
 "NaK liquid metal (coolant)": dict(M=None, g=None, cp=0.94, L=0, rho_liq=870, k=22, phase="liquid-metal"),
 # plasma
 "xenon plasma (electric thruster, needs power)": dict(M=0.131, g=1.66, cp=0.16, L=0, rho_liq=None, k=0.0055, phase="plasma"),
 "argon plasma (needs power)": dict(M=0.040, g=1.67, cp=0.52, L=0, rho_liq=None, k=0.018, phase="plasma"),
}
# the media: stand-in property classes (assumptions; ONLY reported privately)
the = {
 "the [REDACTED media B] heat store (IM008)": dict(M=None, g=None, cp=1.4, L=340, rho_liq=1450, k=0.7, phase="pcm", Tm=118),
 "the TS-M04 MR-fluid carrier (class)": dict(M=None, g=None, cp=1.5, L=0, rho_liq=3000, k=1.0, phase="liquid"),
 "the TS-M08 fusible-alloy paste (class)": dict(M=None, g=None, cp=0.2, L=30, rho_liq=9000, k=15, phase="pcm", Tm=65),
 "the TS-M01 aligned-flake paste (class)": dict(M=None, g=None, cp=1.2, L=0, rho_liq=2000, k=5, phase="paste"),
 "the [REDACTED media B] store, solid -> liquid -> (vapour not used) (IM008)": dict(M=None, g=None, cp=1.4, L=340, rho_liq=1450, k=0.7, phase="pcm", Tm=118),
 "the [REDACTED media A] paste base (liquid metal)": dict(M=None, g=None, cp=0.3, L=0, rho_liq=6400, k=16, phase="liquid-metal"),
}
CASE = {"worst": dict(PVW=10e3, dT=30, T=250, bag=15, film=0.5), "mid": dict(PVW=25e3, dT=60, T=290, bag=30, film=0.7), "best": dict(PVW=40e3, dT=100, T=320, bag=50, film=0.85)}
# PVW = tank performance factor P*V/W_tank in metres (composite tank ~25 km); bag = kg of liquid per kg of light bag/tank for low-pressure liquids
def thrust(s, c):
    k = CASE[c]
    if s["M"] is None: return None
    if s["phase"] == "plasma":   # electric propulsion: Isp high, but the power plant mass dominates; per kg of propellant + tank + 20 kg of power system per kg propellant (stand-in)
        isp = {"worst": 1500, "mid": 2500, "best": 3500}[c]; frac = 1 / (1 + 0.1 + {"worst": 40, "mid": 20, "best": 8}[c]); return dict(isp_s=isp, substance_mass_fraction=frac, impulse_per_kg_system=isp * g0 * frac)
    if s["phase"] == "solid":    # subliming solid: vapour pressure is low; tiny thrust (used for micro-thrusters), Isp of a cold vapour
        isp = 0.5 * math.sqrt(2 * s["g"] / (s["g"] - 1) * R * k["T"] / s["M"]) / g0; frac = k["bag"] / (1 + k["bag"]); return dict(isp_s=isp, substance_mass_fraction=frac, impulse_per_kg_system=isp * g0 * frac)
    if s["phase"] == "gas":
        isp = math.sqrt(2 * s["g"] / (s["g"] - 1) * R * k["T"] / s["M"]) / g0; frac = (s["M"] * k["PVW"] / (R * k["T"]))  # gas mass per tank mass
    elif s["phase"] in ("liquid-vapour",):
        isp = 0.7 * math.sqrt(2 * s["g"] / (s["g"] - 1) * R * k["T"] / s["M"]) / g0; frac = k["bag"] * 0.4   # vapour draw cools the liquid (0.7); medium-pressure tank
    else:  # water / ice: vents as vapour only with heat input; unheated, poor
        isp = 0.35 * math.sqrt(2 * s["g"] / (s["g"] - 1) * R * k["T"] / s["M"]) / g0; frac = k["bag"]
    m_sub = frac / (1 + frac); return dict(isp_s=isp, substance_mass_fraction=m_sub, impulse_per_kg_system=isp * g0 * m_sub)
def heatsink(s, c):
    if s["phase"] in ("vacuum", "plasma"): return None
    k = CASE[c]; q = s["cp"] * k["dT"] + s["L"]; cont = (1 / k["bag"]) if s["phase"] not in ("gas", "vacuum") else (R * k["T"] / (s["M"] * k["PVW"]) if s["M"] else 0)
    return dict(kJ_per_kg_substance=q, kJ_per_kg_system=q / (1 + cont))
def film(s, c):
    if s["phase"] in ("solid", "vacuum", "pcm", "paste", "inert-solid", "plasma"): return None
    h = heatsink(s, c)["kJ_per_kg_substance"]; k = CASE[c]; eff = k["film"] * (1.0 if (s["M"] and s["M"] < 0.02) else 0.8)
    return dict(kJ_per_kg_effective=h * eff)
def filler(s, c):
    if s["phase"] == "plasma": return None
    return dict(k_W_mK=s["k"] * (1.2 if c == "worst" else 1.0))
def buoy(s, c, medium="air"):
    if s["phase"] in ("plasma",): return None
    if s["phase"] == "vacuum": return None   # a vacuum pocket would lift most but no shell material can hold it at useful size without buckling: listed in the report, not ranked
    elif s["phase"] == "gas": rho = 101325 * s["M"] / (R * 288); lift = (1.2 - rho) if medium == "air" else (1000 - rho); note = ""
    else: lift = (1.2 - (s["rho_liq"] or 0)) if medium == "air" else (1000 - (s["rho_liq"] or 1000)); note = ""
    return dict(lift_in_air_kg_m3=lift if medium == "air" else None, note=note)
def store(s, c):
    k = CASE[c]
    if s["phase"] in ("vacuum", "plasma"): return None
    if s["phase"] in ("inert-solid", "solid"): return dict(kg_per_kg_container=k["bag"] * 2)   # solids need only a light bag / strap
    if s["phase"] == "gas": return dict(kg_per_kg_container=s["M"] * k["PVW"] / (R * k["T"]))
    return dict(kg_per_kg_container=k["bag"] * (0.4 if s["phase"] == "liquid-vapour" else 1.0))
LF = {"water": 334, "water ice (sublimation in vacuum)": 334, "ice slurry (water + ice)": 334}   # fusion latent (reversible storage) for water; PCMs use their own L
def heatstore(s, c, name=""):
    k = CASE[c]; lf = s["L"] if s["phase"] == "pcm" else LF.get(name, 0)
    if s["phase"] in ("vacuum", "plasma"): return None
    q = s["cp"] * k["dT"] + lf
    cont = (1 / k["bag"]) if s["phase"] not in ("gas", "vacuum") else (R * k["T"] / (s["M"] * k["PVW"]) if s["M"] else 0)
    if s["phase"] in ("vacuum", "plasma"): return None
    return dict(kJ_per_kg=q / (1 + cont), MJ_per_m3=q * (s["rho_liq"] or 0) / 1000)
def channel(s, c):
    """Pumped coolant in a closed cooling channel: Mouromtseff-style merit ~ rho^0.8 k^0.6 cp^0.4 (forced convection), per unit pumping; gases far below liquids."""
    if s["phase"] in ("vacuum", "plasma", "solid", "inert-solid", "pcm", "paste"): return None
    rho = s["rho_liq"] if s["rho_liq"] else 101325 * 10 * s["M"] / (R * 300)
    return dict(merit=(rho ** 0.8) * (s["k"] ** 0.6) * ((s["cp"] * 1000) ** 0.4) / 1e3)
def beyond(s, c):
    """Released downstream of the nozzle exit into vacuum: the exhaust is supersonic, so nothing released downstream can push on the nozzle or engine; it adds ~0 thrust whatever it is.
    Residual: plume interaction / contamination only (stand-in 0-1% of thrust, the same for every medium within noise)."""
    if s["phase"] == "vacuum": return None
    return dict(thrust_change_pct={"worst": 0.0, "mid": 0.0, "best": 0.0}[c] + 0.0)
USES = {"thrust (released in vacuum)": (thrust, "impulse_per_kg_system", max), "heat sink": (heatsink, "kJ_per_kg_system", max), "film / boundary injection": (film, "kJ_per_kg_effective", max),
        "insulation filler": (filler, "k_W_mK", min), "buoyancy in air": (buoy, "lift_in_air_kg_m3", max), "mass storage": (store, "kg_per_kg_container", max), "heat storage (per volume)": (heatstore, "MJ_per_m3", max), "heat storage (per kg)": (heatstore, "kJ_per_kg", max), "cooling channel (pumped coolant)": (channel, "merit", max), "beyond the nozzle (released into vacuum)": (beyond, "thrust_change_pct", max)}
def geometry(c):
    """One big pocket vs N small pockets (same total volume). Tank mass ~ same for thin-wall spheres (PV/W law), plus a per-pocket fitting / valve mass; failure of one pocket loses 1/N."""
    out = {}
    for N in (1, 4, 16, 64):
        fit = 0.02 * N * {"worst": 1.5, "mid": 1.0, "best": 0.6}[c]; loss_one = 1 / N; connected_loss = 1.0 if N > 1 else 1.0
        out[N] = dict(extra_mass_frac=fit, lost_if_one_fails_unconnected=loss_one, lost_if_one_fails_connected_no_valves=connected_loss, lost_connected_with_check_valves=loss_one, good=1 - fit - loss_one * 0.5)
    return out
def run(subs):
    out = {}
    for u, (fn, key, pick) in USES.items:
        out[u] = {}
        for c in CS:
            vals = {n: (fn(s, c, n) if fn is heatstore else fn(s, c)) for n, s in subs.items}; vals = {n: v for n, v in vals.items if v and v.get(key) is not None}
            best = pick(vals, key=lambda n: vals[n][key]); xs = [v[key] for v in vals.values]; hi, lo = max(xs), min(xs)
            spread = (hi - lo) / abs(hi) if abs(hi) > 1e-12 else 0.0
            out[u][c] = dict(values={n: v[key] for n, v in vals.items}, best=best, spread=spread, matters=spread > 0.05)
    out["_geometry"] = {c: geometry(c) for c in CS}; return out
def tests(pub, both):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    t("cold-gas Isp of nitrogen ~ 70-80 s at room temperature (textbook)", 65 < thrust(PUB["nitrogen"], "mid")["isp_s"] < 85)
    t("helium / hydrogen give higher Isp than air (lighter molecules)", thrust(PUB["hydrogen"], "mid")["isp_s"] > thrust(PUB["helium"], "mid")["isp_s"] > thrust(PUB["air"], "mid")["isp_s"])
    t("compressed air carries < 0.5 kg per kg of tank (it is NOT light to carry)", store(PUB["air"], "best")["kg_per_kg_container"] < 0.5)
    t("water beats air as a heat sink per kg in every case", all(heatsink(PUB["water"], c)["kJ_per_kg_system"] > heatsink(PUB["air"], c)["kJ_per_kg_system"] for c in CS))
    t("vacuum is the best insulation filler", all(pub["insulation filler"][c]["best"] == "vacuum (empty pocket)" for c in CS))
    t("worst / mid / best present for every use", all(set(pub[u]) >= set(CS) for u in USES))
    t("the media evaluated only in the private run", all(n not in pub["heat sink"]["mid"]["values"] for n in the))
    t("beyond the nozzle: substance choice changes nothing (spread 0)", all(not pub["beyond the nozzle (released into vacuum)"][c]["matters"] for c in CS))
    t("inside the flow (thrust) and cooling: choice matters (spread > 50%)", all(pub["thrust (released in vacuum)"][c]["spread"] > 0.5 and pub["heat sink"][c]["spread"] > 0.5 for c in CS))
    t("liquid coolant beats gas coolant in a pumped channel", pub["cooling channel (pumped coolant)"]["mid"]["values"]["water"] > pub["cooling channel (pumped coolant)"]["mid"]["values"]["helium"])
    return T
if __name__ == "__main__":
    pub = run(PUB); both = run({**PUB, **the}); T = tests(pub, both)
    json.dump(dict(public=pub, tests=T, cases=CASE), open(W + "/ck/pockets_main.json", "w"), indent=1, default=str)
    json.dump(dict(with_his=both, his_props=the), open(TS + "/pockets_his_media_private.json", "w"), indent=1, default=str); os.chmod(TS + "/pockets_his_media_private.json", 0o600)
    print(f"{sum(x[1] for x in T)}/{len(T)} pass"); [print("PASS" if x[1] else "FAIL", x[0]) for x in T]
    for u in USES: print(u, {c: (pub[u][c]["best"], round(pub[u][c]["values"][pub[u][c]["best"]], 3)) for c in CS}, "| with the:", {c: both[u][c]["best"] for c in CS})
