#!/usr/bin/env python3
"""Shared first-order physics for the pocket / release / vacuum-flash / outlet / packing / nozzle knobs.
Honest limits used everywhere: into vacuum the throat is CHOKED (mass flow does not rise once P_back/P0 is below the critical ratio); the cooling benefit is the low boiling point, not an infinite vacuum pull; open-loop coolant is lost overboard (mass tradeoff).
Direct holes are the DEFAULT outlet for vacuum-vented / flash cooling (: keep or improve those cooling numbers). Vehicle vents stay an optional packaging alternative. Tiny movable / aimable nozzles (full-sphere, 4 pi sr) are a competing knob.
"""
import math
R = 8.314
CS = ["worst", "mid", "best"]
# tank performance PV/W (m) and usable dT, bag ratio — same as s4b_pockets.py
PVW = {"worst": 10e3, "mid": 25e3, "best": 40e3}
DT = {"worst": 30.0, "mid": 60.0, "best": 100.0}
BAG = {"worst": 15.0, "mid": 30.0, "best": 50.0}

def Tsat_water(P):
    P = max(P, 100.0)
    return 1.0 / (1.0 / 273.16 - R / (0.018 * 2.4e6) * math.log(P / 611.0))

# Approximate Tsat (K) at pressure P (Pa) for a few fluids; water uses Clausius-Clapeyron.
# Others: simple Clausius from a reference (Tref, Pref, L, M).
_FLUID_REF = {
    "water": (273.16, 611.0, 2.40e6, 0.018),
    "ammonia": (239.8, 1.013e5, 1.37e6, 0.017),
    "LN2": (77.35, 1.013e5, 2.00e5, 0.028),
    "LH2": (20.28, 1.013e5, 4.46e5, 0.002),
    "LHe": (4.22, 1.013e5, 2.1e4, 0.004),
    "liquid air": (78.8, 1.013e5, 2.05e5, 0.029),
    "CO2": (194.7, 1.013e5, 5.71e5, 0.044),  # sublimes
    "propane": (231.1, 1.013e5, 4.3e5, 0.044),
}

# Triple points (K, Pa). Below this the fluid freezes in the vent — Tsat is clamped and a flag is set.
TRIPLE = {"water": (273.16, 611.0), "ammonia": (195.4, 6.1e3), "LN2": (63.15, 1.25e4), "LH2": (13.8, 7.0e3), "LHe": (0.0, 0.0), "liquid air": (60.0, 1.2e4), "propane": (85.5, 1e-4), "CO2": (216.6, 5.18e5)}

def Tsat(fluid, P):
    key = fluid if fluid in _FLUID_REF else "water"
    Tref, Pref, L, M = _FLUID_REF[key]
    Tt, Pt = TRIPLE.get(key, (0.0, 0.0))
    P = max(P, 1.0)
    T = 1.0 / (1.0 / Tref - R / (M * L) * math.log(P / Pref))
    froze = P < Pt if Pt > 0 else False
    if froze:
        T = Tt
    return T

def choked_mdot(A, P0, T0, M=0.018, g=1.33, Cd=0.95):
    if T0 <= 0 or A <= 0 or P0 <= 0:
        return 0.0
    return Cd * A * P0 * math.sqrt(g * M / (R * T0)) * (2 / (g + 1)) ** ((g + 1) / (2 * (g - 1)))

def P0_for_mdot(mdot, A, M=0.018, g=1.33, Cd=0.95, fluid="water"):
    """Invert choked flow + Tsat so the evaporator pressure carries mdot through A."""
    P0 = 1000.0
    for _ in range(80):
        T0 = Tsat(fluid, P0)
        m = choked_mdot(A, P0, T0, M=M, g=g, Cd=Cd) or 1e-18
        P0 *= (mdot / m) ** 0.5
        P0 = min(max(P0, 50.0), 2e6)
    return P0, Tsat(fluid, P0)

# ---------- substances for packing / release / cooling (public) ----------
# phase: compressed-gas | cryo-liquid | liquid | solid | pcm
PUB_PACK = {
    "compressed air 200 bar": dict(kind="compressed-gas", M=0.029, P=200e5, T=288, cp=1.00, L=0, g=1.40),
    "compressed air 300 bar": dict(kind="compressed-gas", M=0.029, P=300e5, T=288, cp=1.00, L=0, g=1.40),
    "compressed air 700 bar": dict(kind="compressed-gas", M=0.029, P=700e5, T=288, cp=1.00, L=0, g=1.40),
    "compressed N2 300 bar": dict(kind="compressed-gas", M=0.028, P=300e5, T=288, cp=1.04, L=0, g=1.40),
    "compressed H2 300 bar": dict(kind="compressed-gas", M=0.002, P=300e5, T=288, cp=14.3, L=0, g=1.41),
    "compressed He 300 bar": dict(kind="compressed-gas", M=0.004, P=300e5, T=288, cp=5.19, L=0, g=1.66),
    "liquid air": dict(kind="cryo-liquid", rho=870, Tsat=79, cp=2.0, L=205, insul=("LN2")),
    "LN2": dict(kind="cryo-liquid", rho=806, Tsat=77, cp=2.0, L=200, insul=("LN2")),
    "LH2": dict(kind="cryo-liquid", rho=71, Tsat=20, cp=12.0, L=446, insul=("LH2")),
    "LHe": dict(kind="cryo-liquid", rho=125, Tsat=4.2, cp=5.2, L=21, insul=("LHe")),
    "LOX": dict(kind="cryo-liquid", rho=1140, Tsat=90, cp=1.7, L=213, insul=("LN2")),
    "LCH4": dict(kind="cryo-liquid", rho=422, Tsat=111, cp=3.5, L=511, insul=("LN2")),
    "water": dict(kind="liquid", rho=1000, Tsat=373, cp=4.18, L=2257, M=0.018, g=1.33),
    "ammonia (liquid)": dict(kind="liquid", rho=680, Tsat=240, cp=2.1, L=1370, M=0.017, g=1.31),
    "propane (liquid)": dict(kind="liquid", rho=500, Tsat=231, cp=1.7, L=430, M=0.044, g=1.13),
    "CO2 (liquid, self-pressurised)": dict(kind="liquid", rho=770, Tsat=195, cp=0.85, L=350, M=0.044, g=1.29),
    "water ice": dict(kind="solid", rho=917, Tsat=273, cp=2.1, L=2830),
    "dry ice": dict(kind="solid", rho=1560, Tsat=195, cp=0.85, L=571),
}

# insulation + cryo tank mass per kg of fluid (worst / mid / best). LH2/LHe need more.
INSUL = {
    "LN2": {"worst": 0.20, "mid": 0.10, "best": 0.05},
    "LH2": {"worst": 0.90, "mid": 0.45, "best": 0.22},
    "LHe": {"worst": 1.60, "mid": 0.80, "best": 0.40},
}

def pack(name, case, V=0.01):
    """Mass stored in volume V (m3) and in a 10 kg system budget. Returns dict."""
    s = PUB_PACK[name]; pvw = PVW[case]
    if s["kind"] == "compressed-gas":
        rho = s["P"] * s["M"] / (R * s["T"])
        m = rho * V
        m_tank = s["P"] * V / pvw
        m_sys = m + m_tank
        m_per_kg = m / m_sys
        # 10 kg system: scale volume so m+tank=10
        V10 = 10.0 / (rho + s["P"] / pvw)
        m10 = rho * V10
        cool = m * (s["cp"] * DT[case] + s["L"])  # kJ, L in kJ/kg? L is kJ/kg for liquids; for gas L=0, cp in kJ/kgK
        # fix units: cp kJ/kgK, L kJ/kg for these entries (compressed L=0; cryo/liquid L in kJ/kg)
        return dict(rho=rho, m_in_10L=m, tank=m_tank, m_per_m3=rho, kg_per_kg=m_per_kg, m_in_10kg_budget=m10, cool_kJ_10L=m * (s["cp"] * DT[case] + s["L"]), cool_kJ_10kg=m10 * (s["cp"] * DT[case] + s["L"]), kind=s["kind"])
    if s["kind"] == "cryo-liquid":
        rho = s["rho"]; ins = INSUL[s["insul"]][case]; m = rho * V; m_tank = ins * m; m_sys = m + m_tank
        m10 = 10.0 / (1 + ins)
        return dict(rho=rho, m_in_10L=m, tank=m_tank, m_per_m3=rho / (1) , kg_per_kg=1 / (1 + ins), m_in_10kg_budget=m10, cool_kJ_10L=m * (s["cp"] * max(DT[case], 288 - s["Tsat"]) + s["L"]), cool_kJ_10kg=m10 * (s["cp"] * max(DT[case], 288 - s["Tsat"]) + s["L"]), kind=s["kind"])
    # liquid / solid in a light bag or simple tank
    rho = s["rho"]; ratio = BAG[case]  # kg fluid per kg bag
    m = rho * V; m_tank = m / ratio
    m10 = 10.0 * ratio / (1 + ratio)
    # solids get the same bag/box ratio (first-order)
    cool = m * (s["cp"] * DT[case] + s["L"])
    return dict(rho=rho, m_in_10L=m, tank=m_tank, m_per_m3=rho, kg_per_kg=ratio / (1 + ratio), m_in_10kg_budget=m10, cool_kJ_10L=cool, cool_kJ_10kg=m10 * (s["cp"] * DT[case] + s["L"]), kind=s["kind"])

# ---------- nozzle shapes and dimensions () ----------
# Cd = discharge coefficient of the THROAT (sets mass flow).
# eta_vac = fraction of ideal vacuum thrust from the diverging shape (epsilon).
# cover = relative film / jet coverage of a nearby surface (1 = single round jet).
# atm_loss = extra thrust loss in atmosphere from overexpansion (0-1).
# gimbalable = can be put on a tiny movable mount.
SHAPES = {
    "sharp orifice":        dict(Cd=0.61, eta_vac=0.70, cover=1.0,  atm_loss=0.05, eps0=1,   gimbalable=True,  note="simple direct hole, lowest Cd"),
    "rounded orifice":      dict(Cd=0.95, eta_vac=0.75, cover=1.0,  atm_loss=0.05, eps0=1,   gimbalable=True,  note="default direct hole; higher Cd than sharp, cooler part for the same geometric area"),
    "short tube":           dict(Cd=0.82, eta_vac=0.78, cover=1.1,  atm_loss=0.06, eps0=1.5, gimbalable=True,  note="L/d about 2-4"),
    "conical 15deg":        dict(Cd=0.93, eta_vac=0.92, cover=1.2,  atm_loss=0.15, eps0=16,  gimbalable=True,  note="simple cone"),
    "bell":                 dict(Cd=0.97, eta_vac=0.97, cover=1.2,  atm_loss=0.22, eps0=50,  gimbalable=True,  note="Rao-like bell, best vacuum Isp of the fixed set"),
    "trumpet":              dict(Cd=0.96, eta_vac=0.95, cover=1.3,  atm_loss=0.20, eps0=40,  gimbalable=True,  note="flared"),
    "slit / slot":          dict(Cd=0.72, eta_vac=0.80, cover=2.4,  atm_loss=0.10, eps0=4,   gimbalable=False, note="fan coverage, lower Cd"),
    "annular":              dict(Cd=0.85, eta_vac=0.88, cover=2.0,  atm_loss=0.12, eps0=8,   gimbalable=False, note="ring jet"),
    "showerhead (multi-hole)": dict(Cd=0.90, eta_vac=0.82, cover=3.0, atm_loss=0.08, eps0=4, gimbalable=False, note="area coverage for film / part cooling"),
    "pintle (variable area)": dict(Cd=0.80, eta_vac=0.88, cover=1.8, atm_loss=0.10, eps0=16, gimbalable=False, note="throttleable area"),
    "aerospike":            dict(Cd=0.92, eta_vac=0.93, cover=1.6,  atm_loss=0.04, eps0=25,  gimbalable=False, note="altitude-compensating; holds up in atmosphere"),
}

# throat diameters (m) and expansion ratios and slit aspects
THROAT_D = [0.0005, 0.001, 0.002, 0.005, 0.010, 0.020]  # 0.5 mm .. 20 mm
EPS = [1, 4, 16, 50, 100]
SLIT_AR = [1, 8, 20]

def eta_of_eps(shape, eps, in_atm=False):
    base = SHAPES[shape]["eta_vac"]
    # incomplete expansion at low eps, diminishing returns at high eps
    vac = base * (1 - math.exp(-0.15 * max(eps, 1))) / (1 - math.exp(-0.15 * 50)) * 0.99
    vac = min(0.995, max(0.55, vac))
    if not in_atm:
        return vac
    # overexpanded bells lose more at high eps in atmosphere; aerospike almost does not
    if shape == "aerospike":
        return vac * (1 - 0.04)
    return vac * (1 - SHAPES[shape]["atm_loss"] * math.tanh(eps / 20.0))

def nozzle_mass(shape, d, eps, movable, n, case):
    """kg, first-order: throat scale + bell mass grows with sqrt(eps)*d^2; gimbal adds actuator."""
    fac = {"worst": 1.6, "mid": 1.0, "best": 0.7}[case]
    body = 40.0 * (d ** 2) * (0.4 + 0.15 * math.sqrt(max(eps, 1))) * fac  # 2 mm rounded hole ~ 0.16 g * scale → actually 40*4e-6=1.6e-4 kg; tiny
    # more realistic: 2 mm hole in a fitting is tens of grams
    fitting = (0.04 + 8.0 * d) * fac * (0.6 if shape in ("sharp orifice", "rounded orifice") else 1.0)
    gim = (0.08 * fac + 20.0 * d * fac) if movable else 0.0
    return n * (body + fitting + gim)

# ---------- outlet types ( vents,  direct + movable) ----------
# loss = extra evaporator pressure fraction from ducting / joints
# default = whether this is the default for cooling numbers
OUTLETS = {
    "direct hole": dict(loss={"worst": 0.07, "mid": 0.05, "best": 0.03}, default=True,
                        aim="fixed", sphere=0.0, ram=0.3, note="DEFAULT for vacuum-flash cooling (shortest path, coolest part)"),
    "vehicle vents": dict(loss={"worst": 0.50, "mid": 0.25, "best": 0.10}, default=False,
                          aim="limited", sphere=0.0, ram=1.0, note="optional packaging alternative; longer duct, hotter part, ram during ascent"),
    "tiny movable nozzle (full-sphere)": dict(loss={"worst": 0.20, "mid": 0.12, "best": 0.07}, default=False,
                          aim="full-sphere", sphere=1.0, ram=0.35, note="2-axis gimbal, 4 pi sr; can hit any area, one direction at a time per nozzle; swivel loss + actuator mass"),
    "tiny movable nozzle (single-axis 360)": dict(loss={"worst": 0.16, "mid": 0.10, "best": 0.06}, default=False,
                          aim="circle", sphere=0.4, ram=0.35, note="360 deg yaw only: cannot hit every area (misses the poles of the sphere)"),
}

def flash(Q, case, outlet, shape="rounded orifice", d=0.005, eps=1, n=1, fluid="water", in_atm=False, hotspot=0.0, mission_s=3600.0, closed=False, band="electronics"):
    """Open- or closed-loop evaporative / flash cooling with a chosen outlet and nozzle.
    Q watts; hotspot in 0..1 is the share of heat in a local spot that aim can track.
    closed=True: coolant recycled (inventory only); closed is the ground / long-mission default.
    Returns part temperature, masses, thrust, coverage, and a stand-in good score (higher = better).
    """
    fl_key = {"water": "water", "ammonia (liquid)": "ammonia", "LN2": "LN2", "LH2": "LH2", "LHe": "LHe", "liquid air": "liquid air", "propane (liquid)": "propane", "CO2 (liquid, self-pressurised)": "CO2"}.get(fluid, "water")
    Lmap = {"water": 2.40e6, "ammonia": 1.37e6, "LN2": 2.00e5, "LH2": 4.46e5, "LHe": 2.1e4, "liquid air": 2.05e5, "propane": 4.3e5, "CO2": 5.71e5}
    Mmap = {"water": 0.018, "ammonia": 0.017, "LN2": 0.028, "LH2": 0.002, "LHe": 0.004, "liquid air": 0.029, "propane": 0.044, "CO2": 0.044}
    gmap = {"water": 1.33, "ammonia": 1.31, "LN2": 1.40, "LH2": 1.41, "LHe": 1.66, "liquid air": 1.40, "propane": 1.13, "CO2": 1.29}
    L = Lmap.get(fl_key, 2.40e6); M = Mmap.get(fl_key, 0.018); g = gmap.get(fl_key, 1.33)
    Cd = SHAPES[shape]["Cd"]
    A = n * math.pi * (d / 2) ** 2
    mdot = Q / L if L > 0 else 0.0
    P_throat, T_throat = P0_for_mdot(mdot, A, M=M, g=g, Cd=Cd, fluid=fl_key)
    loss = OUTLETS[outlet]["loss"][case]
    P_evap = P_throat * (1 + loss)
    T_evap = Tsat(fl_key, P_evap)
    # hot-spot: full-sphere aim can point at it (cuts local extra ΔT); fixed hole cannot; vents limited
    local = 15.0 * hotspot  # Kelvin of local peak if unaimed
    if OUTLETS[outlet]["aim"] == "full-sphere":
        local *= 0.15 / max(n, 1) ** 0.5  # one nozzle tracks one spot well; more nozzles help a bit
    elif OUTLETS[outlet]["aim"] == "circle":
        local *= 0.45  # can miss polar spots
    elif outlet == "vehicle vents":
        local *= 1.0  # vents do not aim; same unaimed hotspot as a fixed hole
    T_part = T_evap + local
    nmass = nozzle_mass(shape, d, eps, OUTLETS[outlet]["aim"] in ("full-sphere", "circle"), n, case)
    # hole vs vent mass: a new direct hole needs a fitting; vents reuse existing
    hole_mass = {"worst": 0.6, "mid": 0.4, "best": 0.25}[case] if outlet == "direct hole" else (0.0 if outlet == "vehicle vents" else 0.05 * n)
    if closed:
        # inventory: a few minutes of holdup + hardware; no overboard loss
        m_coolant = mdot * 180.0 + 0.15
        m_lost = 0.0
    else:
        m_coolant = mdot * mission_s
        m_lost = m_coolant
    m_total = nmass + hole_mass + m_coolant
    eta = eta_of_eps(shape, eps, in_atm=in_atm)
    # ideal vac velocity ~ sqrt(2*gamma/(g-1)*R*T/M) * eta
    ve = eta * math.sqrt(max(0.0, 2 * g / (g - 1) * R * T_throat / M))
    thrust = mdot * ve
    # pointing: full-sphere can put thrust on a useful axis; fixed may be misaligned
    point = {"full-sphere": 1.0, "circle": 0.7, "fixed": 0.4, "limited": 0.5}[OUTLETS[outlet]["aim"]]
    useful = 0.0 if closed else thrust * point  # a closed loop does not dump a jet; no thrust credit
    cover = SHAPES[shape]["cover"] * (1.15 if OUTLETS[outlet]["aim"] == "full-sphere" else 1.0)
    ram = OUTLETS[outlet]["ram"] * ({"worst": 0.3, "mid": 0.1, "best": 0.0}[case] if in_atm else 0.0)
    # good: cooler part, less mass, useful thrust, coverage; penalise ram and very cold fluids that freeze electronics (T_part < -20 C for water-like systems is flagged, not scored extra)
    good = score(T_part - 273.15, m_total, useful, cover, ram, band, Q=Q)
    froze = P_evap < ( {"water": 611, "ammonia": 6.1e3, "LN2": 1.25e4, "LH2": 7e3, "liquid air": 1.2e4, "CO2": 5.18e5}.get(fl_key, 0) or 0 )
    return dict(T_part_C=T_part - 273.15, T_evap_C=T_evap - 273.15, P_evap_Pa=P_evap, mdot_g_s=mdot * 1000, m_total_kg=m_total, m_lost_kg=m_lost, thrust_N=thrust, useful_N=useful, cover=cover, Cd=Cd, A_mm2=A * 1e6, good=good, n=n, d_mm=d * 1000, eps=eps, shape=shape, outlet=outlet, fluid=fluid, closed=closed, froze=froze, Q=Q)

def ba_dT(Q, case, k, t_m, A_die=1e-4, A_evap=None, remote=False):
    """ΔT (K) from die to evaporator. Under-die (default): evaporator is behind the die, spreading is small.
    Remote: heat must spread sideways in the plate to a distant evaporator (where high k actually matters)."""
    G = {"worst": 60e6, "mid": 130e6, "best": 250e6}[case]
    if not remote:
        A_evap = A_die
    elif A_evap is None:
        A_evap = 1.6e-3  # 40 mm square
    R_int = 2.0 / (G * A_die)
    R_th = t_m / (k * A_die)
    L = 0.5 * (math.sqrt(A_evap) - math.sqrt(A_die))
    w = 0.5 * (math.sqrt(A_evap) + math.sqrt(A_die))
    R_sp = (L / (k * t_m * w) if (k * t_m * w) > 0 else 1e3) if remote else 0.0
    return Q * (R_int + R_th + R_sp)

# BAs k (film/spreader, from s4_bas kdef, thickness-suppressed only for very thin films)
def k_bas(case, t_m):
    kdef = {"worst": 250.0, "mid": 500.0, "best": 1000.0}[case]
    t_um = t_m * 1e6
    return kdef / (1.0 + 1.0 / max(t_um, 1e-3))  # LAMBDA_UM = 1
K_CU = 400.0
K_AIN = 170.0

def score(T_part_C, m_total, useful, cover, ram, band, Q=100.0):
    """Stand-in good score. Cooler is not always better: electronics and plant loops have a useful band; rockets allow cryo walls; qubits want ~4 K."""
    if band == "electronics":
        over = max(T_part_C - 40.0, 0.0); freeze = max(-10.0 - T_part_C, 0.0)
        tpen = 0.05 * over + 0.04 * freeze + 0.008 * abs(T_part_C - 25.0)
    elif band == "rocket":
        over = max(T_part_C - 400.0, 0.0); freeze = max(-180.0 - T_part_C, 0.0)
        tpen = 0.008 * max(T_part_C, 0.0) + 0.03 * over + 0.02 * freeze
    elif band == "qubit":
        tpen = 0.02 * (T_part_C - (-269.0))  # closer to 4 K is better
    else:  # plant
        over = max(T_part_C - 35.0, 0.0); freeze = max(1.0 - T_part_C, 0.0)
        tpen = 0.05 * over + 0.06 * freeze + 0.005 * abs(T_part_C - 15.0)
    mass_pen = 0.15 * m_total / max(Q / 100.0, 1.0)
    return -tpen - mass_pen + 0.002 * useful + 0.03 * min(cover, 3.0) - ram

def d_sized(Q, n=4, fluid="water", P=2000.0, Cd=0.95):
    """Throat diameter (m) that carries Q at a target evaporator pressure (keeps plant-scale loads from being undersized)."""
    Lmap = {"water": 2.40e6, "ammonia": 1.37e6, "LN2": 2.00e5, "LH2": 4.46e5, "LHe": 2.1e4, "liquid air": 2.05e5, "propane": 4.3e5, "CO2": 5.71e5, "ammonia (liquid)": 1.37e6}
    Mmap = {"water": 0.018, "ammonia": 0.017, "ammonia (liquid)": 0.017, "LN2": 0.028, "LHe": 0.004, "liquid air": 0.029}
    gmap = {"water": 1.33, "ammonia": 1.31, "ammonia (liquid)": 1.31, "LN2": 1.40, "LHe": 1.66, "liquid air": 1.40}
    L = Lmap.get(fluid, 2.40e6); M = Mmap.get(fluid, 0.018); g = gmap.get(fluid, 1.33)
    from math import pi
    T0 = Tsat(fluid if fluid in ("water","LN2","LHe","liquid air") else ("ammonia" if "ammonia" in fluid else "water"), P)
    mdot = Q / L
    m_per_A = choked_mdot(1.0, P, T0, M=M, g=g, Cd=Cd) or 1e-12
    A = mdot / m_per_A
    return max(0.0005, min(0.20, (A / max(n, 1) / pi) ** 0.5 * 2))
