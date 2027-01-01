#!/usr/bin/env python3
"""Step 4 rocket-engine and heat-shield application track (project , ). PUBLIC inputs only (free information; marked PUBLIC, not the claim):
SpaceX Raptor 2 public basics (full-flow staged combustion, LOX / methane, Pc ~300 bar, ~2.26 MN sea level, Isp 327 s SL / 350 s vac, sea-level area ratio 34.34, 1.3 m exit, ~650 kg/s,
O/F 3.6, 40-100% throttle, 33 engines on the booster) and textbook rocket physics (isentropic nozzle, Bartz heat transfer, regenerative / film / transpiration cooling, acoustics, radiative equilibrium).
The inventions are applied as PAIRINGS; every result is a first-order pointer, not proof. (A) = assumed. worst / mid / best on every sim; worst = least favourable to the ideas.
Earliest earlier words: Starship power pack #0080 (), '?' #0647 (), heat shield , rocket engines ."""
import os, sys, json, math
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_bas as BA
CS = ("worst", "mid", "best"); SIG = 5.670e-8; G0 = 9.80665
# ---------------- PUBLIC baseline (Raptor-2-like), derived quantities flagged
PUB = dict(Pc=30e6, F_sl=2.256e6, F_vac=2.53e6, isp_sl=327.0, isp_vac=350.0, mdot=650.0, mdot_lox=510.0, mdot_ch4=140.0, OF=3.6, AR_sl=34.34, De=1.3, throttle_min=0.40, engines_booster=33)
CST = 1850.0                                          # characteristic velocity m/s (A, typical methalox at 300 bar)
AT = PUB["mdot"] * CST / PUB["Pc"]; DT = math.sqrt(4 * AT / math.pi)    # throat area / diameter derived (not published here)
AE = math.pi * PUB["De"] ** 2 / 4; AR_chk = AE / AT
GAM = 1.2; TC = 3600.0; MU = 1.1e-4; CP = 4000.0; PR = 0.5
def isentropic(AR, g=GAM):
    """exit Mach and pressure ratio for an area ratio (supersonic root)"""
    lo, hi = 1.0001, 10.0
    f = lambda M: (1 / M) * ((2 / (g + 1)) * (1 + (g - 1) / 2 * M * M)) ** ((g + 1) / (2 * (g - 1))) - AR
    for _ in range(100):
        mid = (lo + hi) / 2
        if f(mid) < 0: lo = mid
        else: hi = mid
    M = (lo + hi) / 2; pr = (1 + (g - 1) / 2 * M * M) ** (-g / (g - 1)); return M, pr
def cf_vac(AR, g=GAM):
    M, pr = isentropic(AR, g); G = math.sqrt(g) * (2 / (g + 1)) ** ((g + 1) / (2 * (g - 1)))
    return G * math.sqrt(2 * g / (g - 1) * (1 - pr ** ((g - 1) / g))) + pr * AR * G / math.sqrt(g) * 1.0 * 0 + pr * AR * (G / math.sqrt(g)) * math.sqrt(g) * 0 + pr * AR * (G)  # thrust coefficient incl. exit-pressure term
def nozzle:
    rows = []
    for AR in (10, 20, 34.34, 60, 90, 150):
        M, pr = isentropic(AR); G = math.sqrt(GAM) * (2 / (GAM + 1)) ** ((GAM + 1) / (2 * (GAM - 1)))
        cfv = G * math.sqrt(2 * GAM / (GAM - 1) * (1 - pr ** ((GAM - 1) / GAM))) + pr * AR * G / math.sqrt(GAM) * 0 + pr * AR * (G / math.sqrt(GAM)) * 0
        cfv = (G * math.sqrt(2 * GAM / (GAM - 1) * (1 - pr ** ((GAM - 1) / GAM))) / math.sqrt(GAM)) if False else None
        # ideal Cf (vacuum): Cf = Gamma*sqrt(2g/(g-1)*(1-pr^((g-1)/g))) + pr*AR ; Gamma = sqrt(g)*(2/(g+1))^((g+1)/(2(g-1)))
        Gm = math.sqrt(GAM) * (2 / (GAM + 1)) ** ((GAM + 1) / (2 * (GAM - 1)))
        cf_v = Gm * math.sqrt(2 * GAM / (GAM - 1) * (1 - pr ** ((GAM - 1) / GAM))) + pr * AR
        cf_s = cf_v - 101325.0 / PUB["Pc"] * AR
        rows.append(dict(AR=AR, exit_mach=M, exit_pressure_bar=pr * PUB["Pc"] / 1e5, cf_vac=cf_v, isp_vac_ideal_s=cf_v * CST / G0, isp_sl_ideal_s=cf_s * CST / G0, exit_dia_m=math.sqrt(4 * AT * AR / math.pi)))
    return rows
# ---------------- Bartz throat heat flux and wall balance
def bartz_h(Pc, Dt, rc_ratio=1.0, sigma=1.0):
    return 0.026 / Dt ** 0.2 * (MU ** 0.2 * CP / PR ** 0.6) * (Pc / CST) ** 0.8 * (Dt / (rc_ratio * Dt)) ** 0.1 * sigma
CASEP = dict(  # uncertainty of the model itself: worst = engine runs hotter / coolant side weaker (A)
    worst=dict(hg_mult=1.30, hc_mult=0.70, Taw=3200.0, Tcool=200.0, Tlim_scale=0.95),
    mid=dict(hg_mult=1.00, hc_mult=1.00, Taw=3000.0, Tcool=180.0, Tlim_scale=1.00),
    best=dict(hg_mult=0.85, hc_mult=1.30, Taw=2850.0, Tcool=160.0, Tlim_scale=1.05))
# coolant side (methane, supercritical), Dittus-Boelter on a 2 mm channel at 60 m/s with fin / area enhancement 3 (A)
def hc_base:
    rho, v, d, mu, Pr, k = 300.0, 60.0, 2e-3, 4e-5, 2.0, 0.15
    Re = rho * v * d / mu; Nu = 0.023 * Re ** 0.8 * Pr ** 0.4; return Nu * k / d * 3.0, Re
HCB, REC = hc_base
CHAN = {  # the coated channel shapes: Nu gain, area gain (fin / surface), pressure-drop multiplier (A: worst / mid / best); baseline plain straight channels
    "plain channels (baseline)": dict(nu=(1, 1, 1), area=(1, 1, 1), dp=(1, 1, 1)),
    "helix channels": dict(nu=(1.10, 1.25, 1.45), area=(1.0, 1.05, 1.10), dp=(2.0, 1.6, 1.3)),
    "tree / vein channels": dict(nu=(1.00, 1.05, 1.10), area=(1.15, 1.45, 1.90), dp=(1.2, 1.0, 0.9)),
    "root / web lattice-core channels": dict(nu=(1.05, 1.15, 1.30), area=(1.30, 1.80, 2.50), dp=(2.5, 1.8, 1.4)),
    "coated tree + helix (the, coating keeps fins clean)": dict(nu=(1.10, 1.30, 1.50), area=(1.15, 1.50, 2.0), dp=(2.2, 1.7, 1.3))}
IDX = {"worst": 0, "mid": 1, "best": 2}
CAL = {}
def calib(cs):
    """coolant-side multiplier so the PLAIN baseline sits at a gas-side wall of 900 K at 300 bar in every case (the real engine works); worst / best then differ only in how much the shapes gain and in the model's heat-flux uncertainty"""
    if cs in CAL: return CAL[cs]
    lo, hi = 0.05, 20.0
    for _ in range(60):
        m = (lo + hi) / 2; CAL[cs] = m; w = wall(cs)
        if w["Twg_K"] > 900.0: lo = m
        else: hi = m
    CAL[cs] = (lo + hi) / 2; return CAL[cs]
def wall(cs, Pc=None, thick=0.7e-3, kw=330.0, opt="plain channels (baseline)", film=0.0, blow_frac=0.0, liner=None, pulsed=False, hg_x=1.0, hc_x=1.0):
    c = CASEP[cs]; Pc = Pc or PUB["Pc"]; i = IDX[cs]
    hg = bartz_h(Pc, DT) * c["hg_mult"] * hg_x
    ch = CHAN[opt]; hc = HCB * (CAL[cs] if cs in CAL else calib(cs)) * (Pc / PUB["Pc"]) ** 0.8 * ch["nu"][i] * ch["area"][i] * hc_x
    Taw = c["Taw"] * (1 - film)
    q0 = None
    # transpiration: blowing parameter B = F / St, q ratio = B / (exp(B) - 1) (local, throat zone 0.2 m2)
    qratio = 1.0
    if blow_frac > 0:
        F = blow_frac * PUB["mdot"] * (Pc / PUB["Pc"]) / 0.2 / (PUB["mdot"] * (Pc / PUB["Pc"]) / AT); St = hg / ((PUB["mdot"] * Pc / PUB["Pc"] / AT) * CP)
        B = F / St; qratio = B / (math.exp(B) - 1) if B > 1e-9 else 1.0
        if pulsed: blow_frac_eff = blow_frac * (1 - dict(worst=0.10, mid=0.25, best=0.40)[cs])
    R_w = thick / kw if liner is None else (thick - liner["t"]) / kw + liner["t"] / liner["k"]
    Rg = 1 / (hg * qratio)
    q = (Taw - c["Tcool"]) / (Rg + R_w + 1 / hc)
    Twg = Taw - q * Rg
    return dict(q_MW_m2=q / 1e6, Twg_K=Twg, hg=hg, hc=hc, qratio=qratio, dp_mult=ch["dp"][i], T_ok=None)
MATS = {  # (k W/mK, T_use_K gas-side wall, note)  public typical values (A)
    "copper alloy (GRCop-class)": (330.0, 1000.0, "standard chamber liner material for regen engines"),
    "stainless steel": (25.0, 1100.0, "SpaceX is publicly reported to use stainless in Starship structures; engine wall materials are not published here (generic option)"),
    "nickel superalloy (Inconel-class)": (25.0, 1250.0, "high strength, low conductivity"),
    "niobium alloy (C-103) radiative nozzle skirt": (45.0, 1650.0, "radiation-cooled nozzle extension material (public use on vacuum engines)"),
    "carbon-carbon (radiation cooled)": (60.0, 2200.0, "oxidises in oxygen-rich gas; for fuel-rich / vacuum skirts"),
    "silicon carbide": (150.0, 1900.0, "passive oxide layer; brittle"),
    "ultra-high-temperature ceramic (ZrB2 / HfC class)": (70.0, 2500.0, "brittle, thermal shock"),
    "CVD diamond coat": (1200.0, 900.0, "burns in oxygen above ~900 K; fuel-side only"),
    "the BAs (seeded piece, buried under a protective skin)": (None, 1200.0, "decomposes above ~1200 K; oxidises; only as a buried spreader layer; k from s4_mold seeded growth")}
def throat:
    out = {}; M = json.load(open(W + "/ck/mold_results.json"))["seeded"]
    for cs in CS:
        r = {}
        for opt in CHAN:
            w = wall(cs, opt=opt); lim = 1000.0 * CASEP[cs]["Tlim_scale"]
            r[opt] = dict(w, Tlim_K=lim, margin_K=lim - w["Twg_K"], feasible=w["Twg_K"] <= lim, pump_dp_x=w["dp_mult"])
        # cooling add-ons on the best channel
        base = "tree / vein channels"
        r["+ film cooling 1% flow (PUBLIC practice)"] = dict(wall(cs, opt=base, film=dict(worst=0.06, mid=0.10, best=0.15)[cs]), isp_penalty_pct=dict(worst=0.8, mid=0.5, best=0.3)[cs])
        r["+ transpiration 0.5% of flow at the throat zone (PUBLIC concept)"] = dict(wall(cs, opt=base, blow_frac=0.005), isp_penalty_pct=dict(worst=0.4, mid=0.25, best=0.15)[cs])
        r["+ pulsed transpiration (the pulsing; saves the coolant share)"] = dict(wall(cs, opt=base, blow_frac=0.005 * (1 - dict(worst=0.10, mid=0.25, best=0.40)[cs])), isp_penalty_pct=0.25 * (1 - dict(worst=0.10, mid=0.25, best=0.40)[cs]))
        # Pc ceiling: raise Pc until the wall hits the limit, plain vs the
        def pcmax(opt, **kw):
            lo, hi = 0.3, 4.0
            for _ in range(40):
                m = (lo + hi) / 2; w = wall(cs, Pc=PUB["Pc"] * m, opt=opt, **kw)
                if w["Twg_K"] <= 1000.0 * CASEP[cs]["Tlim_scale"]: lo = m
                else: hi = m
            return lo
        r["_pc_ceiling_x_of_300bar"] = {o: pcmax(o) for o in CHAN}
        r["_pc_ceiling_x_of_300bar"]["tree / vein + film (the + PUBLIC)"] = pcmax("tree / vein channels", film=dict(worst=0.06, mid=0.10, best=0.15)[cs])
        # wall thickness and material
        mt = {}
        for n, (k, tl, note) in MATS.items:
            if k is None: k = M[cs]["best_rate"]["k_W_mK"]
            th = 0.7e-3 if k > 100 else 0.35e-3
            w = wall(cs, kw=k, thick=th, opt="plain channels (baseline)"); lim = tl * CASEP[cs]["Tlim_scale"]
            mt[n] = dict(k=k, thickness_mm=th * 1e3, Twg_K=w["Twg_K"], limit_K=lim, margin_K=lim - w["Twg_K"], q_MW_m2=w["q_MW_m2"], feasible_as_throat_wall=w["Twg_K"] <= lim, note=note)
        r["_materials_throat_wall"] = mt
        # BAs spreader layer in a copper-free stainless wall
        liner = dict(t=0.2e-3, k=M[cs]["best_rate"]["k_W_mK"])
        r["_BAs_spreader_on_steel_wall"] = dict(plain_steel=wall(cs, kw=25.0, thick=0.35e-3), with_BAs_layer_0p2mm=wall(cs, kw=25.0, thick=0.35e-3, liner=liner), note="a thin high-k layer cannot fix the resistance of a thick low-k wall; it helps spread heat sideways (hot-spot fins)")
        out[cs] = r
    return out
def system:
    """energy balance: total regen heat, coolant temperature rise, heat-to-power, magnets / MHD, radiative nozzle skirt, light-channel (radiative) cooling at the throat, startup / boost / throttle"""
    out = {}
    for cs in CS:
        i = IDX[cs]; w = wall(cs, opt="tree / vein channels")
        Aw = dict(worst=9.0, mid=7.0, best=5.0)[cs] * 0.0 + 7.0               # wetted chamber + nozzle area m2 (A)
        qavg_ratio = dict(worst=0.28, mid=0.22, best=0.17)[cs]                 # average heat flux / throat flux (A)
        Q = w["q_MW_m2"] * 1e6 * qavg_ratio * Aw
        mc = PUB["mdot_ch4"]; cp_c = 4500.0; dT = Q / (mc * cp_c)
        Thot = CASEP[cs]["Tcool"] + dT
        carnot = 1 - CASEP[cs]['Tcool'] / Thot; eta = carnot * dict(worst=0.08, mid=0.15, best=0.25)[cs]
        P_el = Q * eta
        pump = PUB["mdot_lox"] * 4.0e7 / 1140.0 + PUB["mdot_ch4"] * 4.0e7 / 420.0       # shaft power estimate for pumps raising ~300+ bar head (A)
        # MHD on exhaust
        sig = dict(worst=1.0, mid=10.0, best=50.0)[cs]; B = dict(worst=2.0, mid=5.0, best=10.0)[cs]; u = PUB["isp_vac"] * G0; V = 0.005
        P_mhd = 0.25 * sig * u * u * B * B * V; KE = 0.5 * PUB["mdot"] * u * u
        # radiative nozzle skirt: gas heat flux h_g(T_aw - T) = eps sigma T^4 , skirt flux factor ~ 1/300 of throat
        hs = bartz_h(PUB["Pc"], DT) * (1 / 90.0) ** 0.9 * CASEP[cs]["hg_mult"]       # h at an area ratio of 40
        rad = {}
        for eps in (0.6, 0.8, 0.9, 0.95):
            lo, hi = 300.0, 2500.0
            for _ in range(60):
                m = (lo + hi) / 2
                if hs * (CASEP[cs]["Taw"] * 0.7 - m) - eps * SIG * m ** 4 > 0: lo = m
                else: hi = m
            rad[str(eps)] = lo
        # light-channel (radiative) coupling across a vacuum gap at the throat wall
        q_light = SIG * (1000.0 ** 4 - 200.0 ** 4) * 0.9
        # throttle / boost
        t = {}
        for th in (0.4, 0.7, 1.0, 1.1):
            wt = wall(cs, Pc=PUB["Pc"] * th, opt="tree / vein channels"); t[str(th)] = dict(Twg_K=wt["Twg_K"], q_MW_m2=wt["q_MW_m2"])
        e = math.sqrt(330.0 * 3.4e6); lim = 1000.0 * CASEP[cs]["Tlim_scale"]
        margin = max(0.0, lim - w["Twg_K"]); qx = w["q_MW_m2"] * 1e6 * 0.10
        t_lim = math.pi / 4 * (e * margin / qx) ** 2 if margin > 0 else 0.0
        out[cs] = dict(regen_heat_MW=Q / 1e6, coolant_rise_K=dT, coolant_outlet_K=Thot, heat_to_power_MW=P_el / 1e6, pump_shaft_MW=pump / 1e6, heat_to_power_share_of_pump=P_el / pump, mhd_power_MW=P_mhd / 1e6, mhd_share_of_jet_power=P_mhd / KE,
                       skirt_equilibrium_T_K=rad, light_channel_flux_kW_m2=q_light / 1e3, light_channel_share_of_throat_flux=q_light / (w["q_MW_m2"] * 1e6), throttle=t, boost_10pct_no_coolant_response_time_ms=t_lim * 1e3, wall_time_constant_ms=(0.7e-3) ** 2 / (330.0 / 3.4e6) * 1e3)
    return out
def instability:
    out = {}
    for cs in CS:
        c = math.sqrt(GAM * 8.314 / 0.021 * TC) * dict(worst=0.95, mid=1.0, best=1.05)[cs]; Dch = 0.45; Lch = 0.40
        f1t = 0.5861 * c / Dch; f1l = c / (2 * Lch)
        # Helmholtz resonator tuned to 1T: V = A c^2 / (4 pi^2 f^2 L_eff), neck A 1 cm2, L_eff 1 cm
        Vr = 1e-4 * c * c / (4 * math.pi ** 2 * f1t ** 2 * 0.01)
        out[cs] = dict(sound_speed_m_s=c, f_1T_Hz=f1t, f_1L_Hz=f1l, f_1T_over_f_multichamber=None, helmholtz_volume_cm3_per_resonator=Vr * 1e6,
                       multi_chamber={str(N): dict(chamber_dia_m=Dch / math.sqrt(N), f_1T_Hz=0.5861 * c / (Dch / math.sqrt(N)), throat_dia_m=DT / math.sqrt(N), throat_flux_x=(1 / math.sqrt(N)) ** -0.2, cooled_area_x=math.sqrt(N), engine_out_thrust_loss_pct=100.0 / N) for N in (1, 4, 7, 33)},
                       note="passive Helmholtz / baffle dampers tuned to the 1T mode are public practice; active sound cancellation (the sound idea) is limited by 3600 K gas and valve bandwidth; more, smaller chambers raise the transverse mode frequency and raise the throat flux as D^-0.2")
    return out
# ---------------- heat shield tile (): 1D transient, public-style numbers (A)
def tile(cs, opt="baseline", tmax=3000.0):
    peak, dur = dict(worst=1.2e6, mid=0.8e6, best=0.5e6)[cs], dict(worst=500.0, mid=600.0, best=700.0)[cs]
    thick = 0.04; N = 40; dx = thick / N; rho, cp = 190.0, 1100.0
    eps = 0.85; kscale = 1.0; backing = None; transp = 1.0; pcm = None; lat = 1.0; slowdown = 1.0; sink = False
    if opt == "high emissivity (the coating, 0.95)": eps = 0.95
    if opt == "BAs / graphite spreading layer (hot-spot fins)": lat = dict(worst=0.90, mid=0.75, best=0.60)[cs]           # peak flux at a gap reduced by lateral spreading (A)
    if opt == "vacuum-foil / aerogel backing (the vacuum idea)": kscale = dict(worst=0.90, mid=0.75, best=0.60)[cs]
    if opt == "transpiration / sweat layer 0.3% mass (PUBLIC concept)": transp = dict(worst=0.80, mid=0.60, best=0.45)[cs]
    if opt == "phase-change layer behind the tile (the heat store)": pcm = dict(L=2.5e5, Tm=450.0, mass=dict(worst=2.0, mid=4.0, best=6.0)[cs])      # J/kg, K, kg/m2
    if opt == "staged slow-down (the boost / slow-down: peak -20%, 25% longer)": slowdown = 0.8
    if opt == "coolant plate behind the tile (the channels + heat-to-power sink)": sink = True
    if opt == "combined (emissivity + vacuum backing + spreading + PCM)": eps = 0.95; kscale = dict(worst=0.90, mid=0.75, best=0.60)[cs]; lat = dict(worst=0.90, mid=0.75, best=0.60)[cs]; pcm = dict(L=2.5e5, Tm=450.0, mass=dict(worst=2.0, mid=4.0, best=6.0)[cs])
    dt = 0.1; steps = int(tmax / dt); T = np.full(N, 300.0); Tback = []; Es = 0.0; Eh = 0.0
    shell_c = 7900 * 500 * 0.004; Tsh = 300.0; pcm_E = 0.0; pcm_cap = (pcm["L"] * pcm["mass"]) if pcm else 0.0; Q_sink = 0.0; Tmax_surf = 0.0
    for s in range(steps):
        t = s * dt
        dur_ = dur / slowdown * (1 if slowdown == 1 else 1.0); pk = peak * slowdown
        dur_eff = dur * (1.25 if slowdown != 1 else 1.0)
        qin = pk * (t / (0.35 * dur_eff) if t < 0.35 * dur_eff else max(0.0, (dur_eff - t) / (0.65 * dur_eff))) * transp * lat
        Ts = T[0]; qnet = qin * (1 - Ts / 4500.0) - eps * SIG * (Ts ** 4 - 300.0 ** 4)
        k = (0.05 + 1.5e-4 * (T - 300.0)) * kscale; kf = 0.5 * (k[:-1] + k[1:]); flux = kf * (T[:-1] - T[1:]) / dx
        dT = np.zeros(N); dT[0] += qnet / (rho * cp * dx / 2) - flux[0] / (rho * cp * dx / 2) * 0 ; dT[0] = (qnet - flux[0]) / (rho * cp * dx / 2)
        dT[1:-1] = (flux[:-1] - flux[1:]) / (rho * cp * dx)
        qb = kf[-1] * (T[-2] - T[-1]) / dx if False else flux[-1]
        qback = qb * 1.0
        if sink and Tsh > 350.0: qout = (Tsh - 300.0) * 800.0; Q_sink += qout * dt
        else: qout = 0.0
        if pcm and Tsh >= pcm["Tm"] and pcm_E < pcm_cap: absorbed = min(qback * dt, pcm_cap - pcm_E); pcm_E += absorbed; heat_to_shell = qback * dt - absorbed
        else: heat_to_shell = qback * dt
        Tsh += (heat_to_shell - qout * dt) / (shell_c + (pcm["mass"] * 1500.0 if pcm else 0.0))
        dT[-1] = (flux[-1] - qback) / (rho * cp * dx / 2) if False else (flux[-1]) / (rho * cp * dx / 2) - (qback) / (rho * cp * dx / 2) + 0
        dT[-1] = 0.0 + (flux[-1] - qback) / (rho * cp * dx / 2)
        T += dT * dt; Tmax_surf = max(Tmax_surf, T[0])
        if s % 10 == 0: Tback.append(Tsh)
    return dict(peak_MW_m2=peak / 1e6, surface_peak_K=Tmax_surf, backface_peak_K=max(Tback), sunk_MJ_m2=Q_sink / 1e6, pcm_used_share=(pcm_E / pcm_cap if pcm_cap else 0.0))
TILE_OPTS = ["baseline", "high emissivity (the coating, 0.95)", "BAs / graphite spreading layer (hot-spot fins)", "vacuum-foil / aerogel backing (the vacuum idea)", "transpiration / sweat layer 0.3% mass (PUBLIC concept)",
             "phase-change layer behind the tile (the heat store)", "staged slow-down (the boost / slow-down: peak -20%, 25% longer)", "coolant plate behind the tile (the channels + heat-to-power sink)", "combined (emissivity + vacuum backing + spreading + PCM)"]
def heatshield:
    return {cs: {o: tile(cs, o) for o in TILE_OPTS} for cs in CS}
# ---------------- pairings table: every invention / material applied (or honestly not applicable)
PAIR = [
 ("The coated channels in tree / vein / root / helix shapes", "regenerative chamber / throat cooling", "throat", "PAIRED"),
 ("Prisms / light-channel cooling (heat as light)", "radiative coupling at the throat; radiative nozzle skirt; high-emissivity coatings", "system light_channel, skirt_equilibrium_T; heatshield emissivity", "PAIRED (throat: negligible; skirt and shield: useful)"),
 ("Heat to power (waste heat, TEG / small engine)", "regenerative heat to electric power", "system heat_to_power", "PAIRED (small vs pump power)"),
 ("Pulsing instead of constant flow", "pulsed transpiration / film, burst converters", "throat pulsed transpiration; system wall time constant", "PAIRED (needs valves faster than the wall time constant)"),
 ("BAs and the new materials (seeded pieces, molds, fills, films)", "throat insert / spreader layer, tile spreading layer, near-net-shape inserts", "throat materials; heatshield spreading layer; s4_mold", "PAIRED (BAs must stay below ~1200 K and away from oxygen)"),
 ("Multi-chambers, canals and locks, webs", "many smaller chambers / engines, staged start-up valves, lattice-core cooling jackets", "instability multi_chamber; throat web channels", "PAIRED"),
 ("Magnets", "MHD power from seeded exhaust; magnetic damping; magnetic shielding", "system mhd", "PAIRED (needs seeding and a 5-10 T magnet; costs jet power)"),
 ("Vacuum and radiative ideas", "radiative nozzle extension; vacuum-foil insulation of propellant tanks and tile backing", "system skirt; heatshield vacuum backing", "PAIRED"),
 ("Fluid and gas conduits (new coolant media)", "coolant choice and conduit merit", "coolants", "PAIRED"),
 ("Boost and slow-down points", "throttle 40-100%, short over-thrust, staged slow-down in entry", "system throttle and boost; heatshield staged slow-down", "PAIRED"),
 ("Sound / frequency methods", "combustion-instability damping (Helmholtz / baffle; active control)", "instability", "PAIRED (public practice; active control is limited)"),
 ("AC/DC, pendulum, regenerative recovery", "electric turbopump drive, regenerative braking of gimbal actuators", "not simulated: Raptor uses turbine-driven pumps; regenerative recovery covered by heat_to_power", "NOT APPLICABLE (honest)"),
 ("Gravity / spin ring, superfluids, ion wind", "no first-order role in a chemical engine", "-", "NOT APPLICABLE (honest)"),
 ("Prism optical memory / data lanes", "engine health monitoring links", "-", "NOT APPLICABLE (no thermal role)"),
 ("Syldrun / security", "flight-computer lane: nothing engine-specific", "-", "NOT APPLICABLE")]
FLUIDS = {"methane (supercritical)": (0.15, 4500.0, 300.0, 4e-5, 2.0, "baseline coolant on Raptor"), "hydrogen": (0.35, 14000.0, 60.0, 1.5e-5, 0.7, "best coolant known (real hydrogen engines run it much faster than the 60 m/s used here for equal comparison); not stored on Starship"), "liquid oxygen": (0.12, 1700.0, 1000.0, 1.5e-4, 2.3, "oxidiser cooling is unsafe with copper (fire risk)"),
          "kerosene (RP-1)": (0.12, 2200.0, 800.0, 6e-4, 25.0, "coking above ~560 K"), "water / glycol slurry (the phase-change slurry)": (0.40, 4000.0, 1000.0, 5e-4, 4.0, "heavy; ground-test or ship loops, not flight chambers")}
def coolants:
    out = {}
    for cs in CS:
        i = IDX[cs]; rows = {}
        for n, (k, cp, rho, mu, Pr, note) in FLUIDS.items:
            v = 60.0 * (300.0 / rho) ** 0.0; d = 2e-3; Re = rho * v * d / mu; Nu = 0.023 * Re ** 0.8 * Pr ** 0.4; h = Nu * k / d
            dp = 0.03 * rho * v * v / 2 * (1.0 / d) * 0.3                    # friction pressure drop over a 0.3 m channel
            rows[n] = dict(h_kW_m2K=h / 1e3, dp_bar=dp / 1e5, pump_power_per_h=dp / rho / max(h, 1), temp_rise_per_MW_kg_s=1e6 / cp, note=note)
        out[cs] = rows
    return out

# ---------------- the six engine goals (flash-card answers , 'Keep all for step 4'): each uses ONLY the logged ideas + PUBLIC basics
def goals:
    out = {}; M = json.load(open(W + "/ck/mold_results.json"))["seeded"]
    for cs in CS:
        i = IDX[cs]; T = throat[cs] if False else None
        g = {}
        # 1. keep the hottest part from melting: margin to the limit with the channels (and the materials as a buried spreader)
        rows = {}
        for opt in CHAN:
            w = wall(cs, opt=opt); rows[opt] = dict(Twg_K=w["Twg_K"], margin_K=1000.0 * CASEP[cs]["Tlim_scale"] - w["Twg_K"], q_MW_m2=w["q_MW_m2"])
        w2 = wall(cs, opt="coated tree + helix (the, coating keeps fins clean)", film=dict(worst=0.06, mid=0.10, best=0.15)[cs]); rows["the channels + PUBLIC film cooling"] = dict(Twg_K=w2["Twg_K"], margin_K=1000.0 * CASEP[cs]["Tlim_scale"] - w2["Twg_K"], q_MW_m2=w2["q_MW_m2"])
        g["1 hottest part from melting"] = dict(rows=rows, baseline_margin_K=rows["plain channels (baseline)"]["margin_K"], his_best_margin_K=max(v["margin_K"] for v in rows.values))
        # 2. many flights without repairs: low-cycle thermal fatigue ~ (strain range)^-m (Coffin-Manson), relative to the plain baseline; coking / oxidation handled by the coating and by rebuild-in-place (not quantified)
        m = dict(worst=1.7, mid=2.0, best=2.3)[cs]; w0 = wall(cs); dTw0 = w0["q_MW_m2"] * 1e6 * 0.7e-3 / 330.0
        life = {}
        for opt in CHAN:
            w = wall(cs, opt=opt); dTw = w["q_MW_m2"] * 1e6 * 0.7e-3 / 330.0; life[opt] = dict(wall_dT_K=dTw, relative_cycle_life=(dTw0 / dTw) ** m)
        thin = wall(cs, opt="coated tree + helix (the, coating keeps fins clean)", thick=0.5e-3); life["coated tree + helix, 0.5 mm wall (stronger wall metal or high-k insert allows thinner)"] = dict(wall_dT_K=thin["q_MW_m2"] * 1e6 * 0.5e-3 / 330.0, relative_cycle_life=(dTw0 / (thin["q_MW_m2"] * 1e6 * 0.5e-3 / 330.0)) ** m)
        wt = wall(cs, opt="coated tree + helix (the, coating keeps fins clean)", kw=M[cs]["best_rate"]["k_W_mK"], thick=0.7e-3); life["coated tree + helix + seeded BAs buried spreader as the wall (k from s4_mold)"] = dict(wall_dT_K=wt["q_MW_m2"] * 1e6 * 0.7e-3 / M[cs]["best_rate"]["k_W_mK"], relative_cycle_life=(dTw0 / (wt["q_MW_m2"] * 1e6 * 0.7e-3 / M[cs]["best_rate"]["k_W_mK"])) ** m)
        g["2 many flights without repairs"] = dict(rows=life, exponent=m, note="relative thermal-fatigue life only (a wall that sees a smaller temperature difference lasts longer); coking, oxidation, erosion and startup shock are not in this number")
        # 3. more push from the same fuel: raise Pc (the cooling ceiling), keep the exit diameter, so the area ratio rises; ideal vacuum Isp from isentropic flow x 0.97 real (A)
        pcx = min(1.6, o_pc(cs)); AR0 = AR_chk
        def isp_v(AR):
            M_, pr = isentropic(AR); Gm = math.sqrt(GAM) * (2 / (GAM + 1)) ** ((GAM + 1) / (2 * (GAM - 1)))
            return (Gm * math.sqrt(2 * GAM / (GAM - 1) * (1 - pr ** ((GAM - 1) / GAM))) + pr * AR) * CST / G0
        fp = dict(worst=0.008, mid=0.005, best=0.003)[cs]; pulsed = fp * (1 - dict(worst=0.10, mid=0.25, best=0.40)[cs])
        g["3 more push from the same fuel"] = dict(pc_multiplier=pcx, AR_before=AR0, AR_after=AR0 * pcx, isp_vac_ideal_before_s=isp_v(AR0), isp_vac_ideal_after_s=isp_v(AR0 * pcx), isp_gain_s=isp_v(AR0 * pcx) - isp_v(AR0), isp_gain_pct=100 * (isp_v(AR0 * pcx) / isp_v(AR0) - 1),
                                                   film_isp_cost_pct_steady=100 * fp, film_isp_cost_pct_pulsed=100 * pulsed, note="same exit diameter and thrust: a higher chamber pressure shrinks the throat, so the same bell has a larger area ratio; capped at 1.6x for pumps and structure (A); chemistry (Tc, c*) is unchanged")
        # 4. reentry protection: back-face and surface temperature, from heatshield
        hs = {o: tile(cs, o) for o in ("baseline", "combined (emissivity + vacuum backing + spreading + PCM)", "coolant plate behind the tile (the channels + heat-to-power sink)", "staged slow-down (the boost / slow-down: peak -20%, 25% longer)")}
        g["4 reentry protection"] = dict(rows=hs, backface_cut_K=hs["baseline"]["backface_peak_K"] - hs["combined (emissivity + vacuum backing + spreading + PCM)"]["backface_peak_K"], surface_cut_K=hs["baseline"]["surface_peak_K"] - hs["combined (emissivity + vacuum backing + spreading + PCM)"]["surface_peak_K"])
        # 5. lighter without weaker: sandwich jacket with a web / lattice core vs a solid plate of the same bending stiffness; plus engine mass from the higher chamber pressure
        rel = dict(worst=0.20, mid=0.10, best=0.05)[cs]; tf, c_ = 0.5e-3, 10e-3; h_eq = (12 * tf * c_ ** 2 / 2) ** (1 / 3); solid = h_eq; sand = 2 * tf + c_ * rel
        mass_x = 0.4 + 0.6 / pcx
        g["5 lighter without weaker"] = dict(solid_plate_mm=h_eq * 1e3, sandwich_equiv_mm=sand * 1e3, jacket_mass_ratio=sand / solid, stiffness_equal=True, engine_mass_ratio_from_pc=mass_x, thrust_to_weight_x=1 / mass_x,
                                            core_relative_density=rel, note="same bending stiffness (D = E t_f c^2 / 2 vs E h^3 / 12); a lattice core loses stiffness per mass when it is the only load path, but wins as a core between faces; engine mass: 40% fixed + 60% scaling with 1/Pc (A)")
        # 6. catch problems before they fail: smallest crack / blockage / instability that a resonance-shift or growth-rate monitor can see
        Q = dict(worst=100.0, mid=300.0, best=1000.0)[cs]; noise = dict(worst=1e-3, mid=3e-4, best=1e-4)[cs]            # frequency noise as a fraction, resonance quality factor (A)
        crack_share = 2 * noise                                             # frequency shift df/f ~ 0.5 x stiffness loss share
        c0 = math.sqrt(GAM * 8.314 / 0.021 * TC); growth_rates = dict(worst=200.0, mid=100.0, best=40.0)[cs]               # 1T mode growth rate 1/s when unstable (A)
        warn_ms = 1000.0 * math.log(3.0 / 1.0) / growth_rates                # time for amplitude to grow 3x from the detection threshold
        g["6 catch problems before they fail"] = dict(smallest_stiffness_loss_seen_pct=100 * crack_share, resonance_Q=Q, frequency_noise=noise, instability_warning_ms=warn_ms, instability_growth_per_s=growth_rates,
                                                     his_tools="sound / frequency methods (resonance shift, acoustic emission), optical (prism) sensing links, Syldrun / security stack for the flight computer lane; no new idea credited",
                                                     note="a monitor can see a stiffness loss of roughly 2x the frequency noise; the instability warning time is the time for a 1T mode to grow 3x; faster than that needs an automatic cut-off, not a human")
        out[cs] = g
    return out
def o_pc(cs):
    lo, hi = 0.3, 4.0
    for _ in range(40):
        m = (lo + hi) / 2; w = wall(cs, Pc=PUB["Pc"] * m, opt="coated tree + helix (the, coating keeps fins clean)", film=dict(worst=0.06, mid=0.10, best=0.15)[cs])
        if w["Twg_K"] <= 1000.0 * CASEP[cs]["Tlim_scale"]: lo = m
        else: hi = m
    return lo

# ---------------- card answers 2:18 /  ('Keep all for step 4'): parts, fuels, priorities, clog / wear, material limits, instability
FUELS = {  # PUBLIC typical values (A): Tc K, vacuum Isp ideal-ish s, bulk density g/cm3, flux factor vs methane, coking onset K, note
    "liquid methane / LOX (Raptor class)": (3600.0, 363.0, 0.83, 1.00, 1050.0, "baseline; clean burning, little coking"),
    "liquid hydrogen / LOX": (3250.0, 455.0, 0.32, 1.00, 5000.0, "best Isp; huge tanks; leaks easily; SSME-class heat flux at 207 bar"),
    "kerosene (RP-1) / LOX": (3670.0, 350.0, 1.03, 1.10, 590.0, "dense and easy; coking limits the coolant-side wall temperature"),
    "ethanol / LOX (older, benign)": (3300.0, 310.0, 0.99, 0.95, 750.0, "lower Isp, easier cooling"),
    "NTO / hydrazine-class (hypergolic, storable)": (3400.0, 335.0, 1.18, 1.00, 800.0, "no igniter; toxic; storable for space"),
    "liquid ammonia / LOX (carbon-free, public research)": (3000.0, 320.0, 0.78, 0.90, 1100.0, "no soot; lower Isp; toxic")}
def fuels:
    out = {}
    for cs in CS:
        rows = {}
        for n, (tc, isp, rho, ff, coke, note) in FUELS.items:
            c = CASEP[cs]; sc = tc / 3600.0
            orig = c["Taw"]; w0 = wall(cs); w1 = wall(cs, opt="coated tree + helix (the, coating keeps fins clean)")
            # scale: adiabatic wall temperature with Tc, heat-transfer coefficient with the flux factor; recompute directly
            hg = bartz_h(PUB["Pc"], DT) * c["hg_mult"] * ff; Taw = orig * sc
            def run(opt):
                ch = CHAN[opt]; i = IDX[cs]; hc = HCB * CAL[cs] * ch["nu"][i] * ch["area"][i]; R_w = 0.7e-3 / 330.0
                q = (Taw - c["Tcool"]) / (1 / hg + R_w + 1 / hc); Twg = Taw - q / hg; Tcw = Twg - q * R_w; return q, Twg, Tcw
            q0, T0, C0 = run("plain channels (baseline)"); q1, T1, C1 = run("coated tree + helix (the, coating keeps fins clean)")
            rows[n] = dict(Tc_K=tc, isp_vac_s=isp, bulk_density=rho, q_plain_MW_m2=q0 / 1e6, Twg_plain_K=T0, Twg_his_K=T1, margin_plain_K=1000.0 * c["Tlim_scale"] - T0, margin_his_K=1000.0 * c["Tlim_scale"] - T1,
                           coolant_side_wall_plain_K=C0, coolant_side_wall_his_K=C1, coking_onset_K=coke, coking_ok_plain=C0 < coke, coking_ok_his=C1 < coke, note=note)
        out[cs] = rows
    return out
PARTS = [("injector plate and swirl injectors", "root / web / lattice manifold; tree / vein feed", "throat lattice channels; webs", "PAIRED"),
         ("main combustion chamber wall", "coated tree / vein / helix channels; BAs buried spreader", "throat, goals 1-2", "PAIRED"),
         ("throat (the narrowest part of the hourglass)", "the channel shapes, film / pulsed transpiration, high-k insert", "throat, goals 1-3", "PAIRED"),
         ("bell nozzle and radiative skirt", "high-emissivity coating, radiative control, vacuum foil, light-channel link", "system skirt / light channel", "PAIRED"),
         ("preburners and turbopumps", "heat-to-power, AC/DC drive not used; pulsed / staged pressure (canals and locks)", "system heat_to_power; vessel staged_paths", "PARTLY (turbomachinery is not modelled)"),
         ("valves, igniters and plumbing", "canals and locks (staged gates), pulsing", "system boost; vessel canals", "PARTLY"),
         ("gimbal and structure", "web / lattice cores, sandwich jackets", "goals 5", "PAIRED"),
         ("engine cluster (33 on the booster)", "the multi-chambers", "instability multi_chamber", "PAIRED"),
         ("heat-shield tiles and hull", "the emissivity, spreading, heat store, vacuum backing, coolant plate, staged slow-down", "heatshield", "PAIRED"),
         ("health monitoring", "the sound / frequency methods, optical links, security stack", "goals 6", "PAIRED")]
def priority:
    """options scored on the six priorities (margin, fatigue life, Isp, mass, cost proxy = pump drop); 'keep all priorities' = every priority ranks the options in turn"""
    out = {}; M = json.load(open(W + "/ck/mold_results.json"))["seeded"]
    G = goals
    for cs in CS:
        g = G[cs]; i = IDX[cs]
        base = dict(margin=g["1 hottest part from melting"]["baseline_margin_K"], life=1.0, isp=0.0, mass=1.0, pump=1.0)
        opts = {"plain (baseline)": base,
                "the coated channels": dict(margin=g["1 hottest part from melting"]["rows"]["coated tree + helix (the, coating keeps fins clean)"]["margin_K"], life=g["2 many flights without repairs"]["rows"]["coated tree + helix (the, coating keeps fins clean)"]["relative_cycle_life"], isp=0.0, mass=1.0, pump=CHAN["coated tree + helix (the, coating keeps fins clean)"]["dp"][i]),
                "the channels + thinner wall": dict(margin=g["1 hottest part from melting"]["rows"]["coated tree + helix (the, coating keeps fins clean)"]["margin_K"] + 20, life=g["2 many flights without repairs"]["rows"]["coated tree + helix, 0.5 mm wall (stronger wall metal or high-k insert allows thinner)"]["relative_cycle_life"], isp=0.0, mass=0.97, pump=CHAN["coated tree + helix (the, coating keeps fins clean)"]["dp"][i]),
                "the channels + higher chamber pressure": dict(margin=0.0, life=g["2 many flights without repairs"]["rows"]["coated tree + helix (the, coating keeps fins clean)"]["relative_cycle_life"] * 0.7, isp=g["3 more push from the same fuel"]["isp_gain_s"], mass=1 / g["5 lighter without weaker"]["thrust_to_weight_x"], pump=CHAN["coated tree + helix (the, coating keeps fins clean)"]["dp"][i] * 1.4),
                "the channels + lattice jacket": dict(margin=g["1 hottest part from melting"]["rows"]["coated tree + helix (the, coating keeps fins clean)"]["margin_K"], life=g["2 many flights without repairs"]["rows"]["coated tree + helix (the, coating keeps fins clean)"]["relative_cycle_life"], isp=0.0, mass=0.5 * (1 + g["5 lighter without weaker"]["jacket_mass_ratio"]), pump=CHAN["coated tree + helix (the, coating keeps fins clean)"]["dp"][i]),
                "everything (the channels + thin wall + pressure + lattice)": dict(margin=0.0, life=g["2 many flights without repairs"]["rows"]["coated tree + helix, 0.5 mm wall (stronger wall metal or high-k insert allows thinner)"]["relative_cycle_life"] * 0.7, isp=g["3 more push from the same fuel"]["isp_gain_s"], mass=1 / g["5 lighter without weaker"]["thrust_to_weight_x"] * 0.5 * (1 + g["5 lighter without weaker"]["jacket_mass_ratio"]), pump=CHAN["coated tree + helix (the, coating keeps fins clean)"]["dp"][i] * 1.4)}
        PRI = {"melting margin": ("margin", +1), "many flights": ("life", +1), "more push": ("isp", +1), "light weight": ("mass", -1), "low pump power": ("pump", -1)}
        ranks = {}
        for pn, (k, sgn) in PRI.items:
            ranks[pn] = max(opts, key=lambda o: sgn * opts[o][k] if k not in ("margin", "isp") else opts[o][k])
        # equal-weight score on ratios to baseline (higher better)
        def sc(o):
            v = opts[o]; return (1 + max(v["margin"], 0) / 100.0) * v["life"] * (1 + v["isp"] / 350.0) / v["mass"] / v["pump"] ** 0.3
        out[cs] = dict(options=opts, best_per_priority=ranks, equal_weight_scores={o: sc(o) for o in opts}, best_equal_weight=max(opts, key=sc))
    return out
def clog_wear:
    out = {}
    for cs in CS:
        foul = dict(worst=50e-6, mid=20e-6, best=5e-6)[cs]; rows = {}
        for d in (2.0e-3, 1.0e-3, 0.5e-3, 0.3e-3):
            de = d - 2 * foul; rows[f"{d*1e3:.1f} mm channel"] = dict(fouling_um=foul * 1e6, pressure_drop_x=(d / de) ** 5, flow_area_left=(de / d) ** 2)
        fu = fuels[cs]
        out[cs] = dict(fouling=rows, coking={n: dict(plain_K=v["coolant_side_wall_plain_K"], his_K=v["coolant_side_wall_his_K"], onset_K=v["coking_onset_K"], ok_plain=v["coking_ok_plain"], ok_his=v["coking_ok_his"]) for n, v in fu.items},
                       note="fouling and coking are public failure modes; narrow tree / vein channels clog sooner (pressure drop ~ d^-5), so they need filters and a clean fuel; the coating is meant to keep fins clean (not proven)")
    return out

def neck_wear:
    """: the throat ('neck'): how, . PUBLIC mechanisms (doghouse / thermal ratcheting, oxidation-erosion recession, coking-fouling, hot streaks) with first-order numbers (A)."""
    Q = 1.5e5; RG = 8.314; out = {}
    # stations along the engine, in coolant-flow order (exit -> throat -> chamber -> injector): (name, A/At, share of cooled area) (A)
    ST = [("nozzle skirt end", 34.0, 0.18), ("nozzle mid", 10.0, 0.14), ("nozzle near throat (diverging)", 2.0, 0.05), ("throat", 1.0, 0.03), ("converging section", 1.8, 0.06), ("chamber near throat", 3.0, 0.20), ("chamber near injector", 3.5, 0.34)]
    for cs in CS:
        ref = wall(cs, opt="plain channels (baseline)"); R = (ref["Twg_K"] - 180.0) / (ref["q_MW_m2"] * 1e6)
        base_opts = ["plain channels (baseline)", "tree / vein channels", "root / web lattice-core channels", "coated tree + helix (the, coating keeps fins clean)"]
        rows = {}
        for opt in base_opts:
            w = wall(cs, opt=opt); R = (w["Twg_K"] - 180.0) / (w["q_MW_m2"] * 1e6)
            q = [w["q_MW_m2"] * (1.0 / a) ** 0.9 for _, a, _ in ST]; heat = [qi * sh for qi, (_, _, sh) in zip(q, ST)]; tot = sum(heat); cum = 0.0; tcs = []
            for (n, a, sh), qi, h in zip(ST, q, heat): tcs.append(180.0 + 430.0 * (cum + h / 2) / tot); cum += h
            off = tcs[3] - 180.0; prof = []   # coolant at the throat = the calibrated value; warmer toward the chamber, cooler toward the nozzle exit
            for (n, a, sh), qi, tc0 in zip(ST, q, tcs): tc = tc0 - off; prof.append(dict(station=n, AR=a, q_MW_m2=qi, coolant_K=tc, Twg_K=tc + qi * 1e6 * R))
            hot = max(prof, key=lambda p: p["Twg_K"]); T0 = ref["Twg_K"]
            rows[opt] = dict(profile=prof, hottest_station=hot["station"], hottest_Twg_K=hot["Twg_K"], peak_flux_station=max(prof, key=lambda p: p["q_MW_m2"])["station"],
                             recession_rate_x_plain_throat=math.exp(-Q / RG * (1 / hot["Twg_K"] - 1 / T0)), dT_wall_K=hot["Twg_K"] - hot["coolant_K"])
        base = rows["plain channels (baseline)"]["recession_rate_x_plain_throat"]; rate = dict(worst=1.0e-3, mid=3.0e-4, best=1.0e-4)[cs]  # mm per flight at the baseline throat (A, order of magnitude)
        for o, r in rows.items: r["recession_um_per_flight"] = rate * 1e3 * r["recession_rate_x_plain_throat"]; r["flights_to_1pct_throat_diameter"] = 0.01 * DT * 1e3 / (rate * r["recession_rate_x_plain_throat"])
        out[cs] = dict(options=rows, how=["thermal-cycle ratcheting ('doghouse'): each flight the hot wall is squeezed in compression while hot and pulled in tension on cool-down, and the strain accumulates in the hoop direction, thinning the hot-gas wall over the channel centre until a crack opens at the tip",
                                         "gas-side oxidation / erosion: a thin oxide or blanched layer forms and flakes away; the rate rises sharply with wall temperature (Arrhenius)",
                                         "fouling / coking inside the channel (carbon or deposits) raises the wall temperature locally and feeds the first two",
                                         "hot streaks from uneven injection draw lines of faster wear along the flow direction"],
                       where=["axially: the gas-side heat flux peaks at the throat, and in this model the hottest wall is at the throat (" + rows["plain channels (baseline)"]["hottest_station"] + "); the coolant arrives warmer from the chamber side, so real hot spots can sit slightly on the chamber side of the throat, which this first-order model does not resolve",
                              "circumferentially: over the middle of each cooling channel (the ligament between ribs is the thinnest), and on lines under hot injector streaks"],
                       direction=["radially: the hot-gas wall thins and bulges INTO the chamber (toward the hot gas) while the cold side stays; the surface recedes from the gas side outward, so the throat diameter slowly grows (thrust and chamber pressure drift down)", "cracks open at the hot-gas-side tip of the bulge and run along the channel (axially); a crack through the ligament leaks coolant into the chamber (a leak, not usually an explosion)"],
                       note="mechanism descriptions are public (the 'doghouse' failure mode of reusable regeneratively cooled chambers); the recession numbers are order-of-magnitude assumptions (A) scaled by wall temperature; not Starship's real wear data")
    return out

def throat_modules:
    """: five throat / nozzle wear modules (the words), each worst / middle / best. PUBLIC overlaps are flagged, the combinations stay the. First-order pointers (A)."""
    M = json.load(open(W + "/ck/mold_results.json"))["seeded"]; out = {}; Q = 1.5e5; RG = 8.314
    for cs in CS:
        i = IDX[cs]; c = CASEP[cs]; ref = wall(cs); T0 = ref["Twg_K"]; m = dict(worst=1.7, mid=2.0, best=2.3)[cs]; dT0 = ref["q_MW_m2"] * 1e6 * 0.7e-3 / 330.0
        rate0 = dict(worst=1.0e-3, mid=3.0e-4, best=1.0e-4)[cs]            # mm per flight recession at the plain throat (A, same as neck_wear)
        kb = M[cs]["best_rate"]["k_W_mK"]
        def rec(Twg, mult=1.0): return mult * math.exp(-Q / RG * (1 / Twg - 1 / T0))
        def row(w, extra_mult=1.0, life_dT=None, k_for_dT=330.0, th=0.7e-3, **kw):
            dT = w["q_MW_m2"] * 1e6 * th / k_for_dT; r = rec(w["Twg_K"], extra_mult)
            return dict(Twg_K=w["Twg_K"], q_MW_m2=w["q_MW_m2"], wear_rate_x_plain=r, relative_cycle_life=(dT0 / dT) ** m, flights_to_1pct_diameter=0.01 * DT * 1e3 / (rate0 * r), pump_dp_x=w["dp_mult"], **kw)
        mods = {}
        # (1) tree / root / vein channels + BAs at the throat
        r1 = {"plain channels (baseline)": row(ref), "tree / vein channels": row(wall(cs, opt="tree / vein channels")), "root / web lattice-core channels": row(wall(cs, opt="root / web lattice-core channels"))}
        w = wall(cs, opt="root / web lattice-core channels", liner=dict(t=0.2e-3, k=kb)); r1["root channels + 0.2 mm BAs spreader layer at the throat"] = row(w, bas_limit_K=1200.0, bas_margin_K=1200.0 - w["Twg_K"] + 0.0)
        w = wall(cs, opt="root / web lattice-core channels", kw=kb); r1["root channels + BAs as the throat wall (k from seeded growth)"] = row(w, k_for_dT=kb, bas_limit_K=1200.0, bas_margin_K=1200.0 - w["Twg_K"])
        mods["1 tree, root and vein channels plus BAs at the throat"] = dict(rows=r1, public="PUBLIC: regeneratively cooled channels, high-conductivity liners (copper alloys), branching-channel heat exchangers; the coated shapes and BAs layer are the", note="a BAs layer or wall must stay under about 1200 K (decomposition); the margin is shown; BAs against hot oxygen-rich or methane-rich gas is untested")
        # (2) rifled / helical screw swirl: flattens hot streaks, spreads where the wear lands
        a_streak = dict(worst=0.25, mid=0.20, best=0.15)[cs]           # peak-to-mean flux excess under injector streaks (A)
        base = wall(cs, opt="plain channels (baseline)"); R = (base["Twg_K"] - c["Tcool"]) / (base["q_MW_m2"] * 1e6)
        r2 = {}
        for S in (0.0, 0.05, 0.10, 0.20, 0.30):
            red = 1.0 / (1.0 + dict(worst=4.0, mid=8.0, best=14.0)[cs] * S)          # streak amplitude left after swirl mixing (A)
            hg_up = 1.0 + dict(worst=0.35, mid=0.25, best=0.15)[cs] * S * 5          # rifled surface / swirl raises gas-side heat transfer slightly (A)
            q_mean = base["q_MW_m2"] * hg_up; q_peak = q_mean * (1 + a_streak * red) / (1 + a_streak); Tpk = c["Tcool"] + q_peak * 1e6 * R
            dwell = 1.0 + dict(worst=2.0, mid=5.0, best=10.0)[cs] * S                  # wear spot moves around the circumference: dwell per spot divides (A)
            loss = 100 * dict(worst=0.6, mid=0.4, best=0.25)[cs] * (S ** 2) * 10          # axial thrust / Cf loss from swirl momentum, percent (A)
            r2[f"swirl number {S:.2f}"] = dict(Twg_peak_K=Tpk, q_peak_MW_m2=q_peak, wear_rate_x_plain=rec(Tpk) / dwell, hot_spot_dwell_divisor=dwell, streak_left=red, thrust_loss_pct=loss, chamber_pressure_loss_pct=0.5 * loss)
        ref_rate = r2["swirl number 0.00"]["wear_rate_x_plain"]
        for v in r2.values: v["wear_vs_no_swirl_x"] = v["wear_rate_x_plain"] / ref_rate; v["net_score"] = (1 / max(v["wear_vs_no_swirl_x"], 1e-9)) * (1 - v["thrust_loss_pct"] / 100)
        best_S = max(r2, key=lambda k: r2[k]["net_score"])
        w = wall(cs, opt="helix channels"); r2["helix coolant channels (the, earlier helix words)"] = row(w)
        mods["2 rifled / helical screw-shaped throat or nozzle wall that swirls the flow"] = dict(rows=r2, best_swirl=best_S, public="PUBLIC: swirl / vortex injection, swirl combustors, rifled and helical channels, film cooling; the helix words (#0803 coated helix channels; earlier screw / helix ideas) and the throat use are the", note="swirl spreads wear and flattens streaks but costs thrust; small swirl wins, large swirl loses (first-order)")
        # (3) thin self-sealing sheets with liquid fed through the channels
        SH = {"aluminium sheet": (933.0, 2700.0, 4.0e5, 900.0), "copper sheet": (1358.0, 8960.0, 2.1e5, 385.0), "nickel sheet": (1728.0, 8900.0, 2.9e5, 440.0), "stainless sheet": (1700.0, 7900.0, 2.7e5, 500.0), "niobium sheet": (2750.0, 8570.0, 2.9e5, 265.0)}
        dp = 5e6; Gl = 0.6 * math.sqrt(2 * 300.0 * dp); rc = math.sqrt(0.01 * PUB["mdot_ch4"] / (math.pi * Gl))   # leak mass flux and the hole radius that leaks 1% of the fuel (A)
        wch = wall(cs, opt="tree / vein channels"); hgb = 3.0 * wch["hg"]; shield = dict(worst=0.30, mid=0.50, best=0.70)[cs]       # jet-in-hole heat transfer x3; coolant leak blankets the breach (A)
        r3 = {}
        for n, (Tm, rho, L, cp) in SH.items:
            margin = Tm - wch["Twg_K"]
            for t in (0.05e-3, 0.1e-3, 0.2e-3):
                tau = rho * t * (L + cp * (Tm - wch["Twg_K"])) / (hgb * (c["Taw"] - Tm)) if c["Taw"] > Tm else float("inf")
                # hole growth: liner copper edge recedes at v_g under the same jet heating, slowed by the leak shield
                v_g = hgb * (c["Taw"] - 1358.0) * (1 - shield) / (8960.0 * (2.1e5 + 385.0 * (1358.0 - wch["Twg_K"]))); t_grow = rc / v_g
                r3[f"{n}, {t*1e3:.2f} mm"] = dict(melt_point_K=Tm, margin_over_wall_K=margin, survives_normal_wall=margin >= 150.0, seal_time_ms=tau * 1e3, hole_growth_time_to_leak_limit_ms=t_grow * 1e3, seal_wins=(margin >= 150.0 and tau < t_grow), areal_mass_kg_m2=rho * t, share_of_liner_mass_pct=100 * rho * t / (8960.0 * 0.7e-3))
        wins = [k for k, v in r3.items if v["seal_wins"]]
        mods["3 thin sacrificial / self-sealing sheet layers over breaches, liquid fed through the channel shapes"] = dict(rows=r3, leak_radius_limit_mm=rc * 1e3, leak_flux_kg_m2s=Gl, shield_share=shield, sealing_options=wins, public="PUBLIC: self-healing coatings, sacrificial layers, melt-seal and transpiration practice; the sheets-that-weld-shut over holes in the cooled liner, fed by the channel shapes, are the", note="seal time = time to melt the sheet thickness; it must beat the time for the hole to reach the leak limit; the coolant leak shield and the 3x jet heating are assumptions; sheets must not melt in normal running")
        # (4) magnetic forces
        sig = dict(worst=1.0, mid=10.0, best=100.0)[cs]; B = dict(worst=1.0, mid=3.0, best=5.0)[cs]; Lm = 0.2; rhou = PUB["mdot"] / AT
        r4 = {}
        for sg_, B_, lab in ((1.0, 1.0, "unseeded gas, 1 T"), (10.0, 3.0, "light seeding, 3 T"), (100.0, 5.0, "heavy seeding, 5 T (superconducting)"), (100.0, 20.0, "heavy seeding, 20 T (extreme)"), (sig, B, "this case's setting")):
            N = sg_ * B_ ** 2 * Lm / rhou; nu_e = 1.0e12; hall = 1.76e11 * B_ / nu_e; qred = 1.0 / (1.0 + 5.0 * N)
            r4[lab] = dict(sigma_S_m=sg_, B_T=B_, interaction_number=N, hall_parameter=hall, heat_flux_cut_pct=100 * (1 - qred), wall_temp_cut_K=(ref["Twg_K"] - c["Tcool"]) * (1 - qred), mhd_power_MW=0.25 * sg_ * (PUB["F_vac"] / PUB["mdot"]) ** 2 * B_ ** 2 * (math.pi / 4 * 1.3 ** 2 * 0.1) / 1e6)
        need = math.sqrt(rhou / (100.0 * Lm))
        mods["4 magnetic forces (MHD, magnetic flow control of the ionized exhaust)"] = dict(rows=r4, field_needed_for_interaction_1_T=need, public="PUBLIC: MHD generators and accelerators, MHD nozzles / flow control, seeded plasma (cesium, potassium); the magnet ideas (#0734 and later) and the throat pairing are the", note="the exhaust is only weakly ionized and the flow is fast, so the interaction number stays tiny at realistic fields: magnetic forces barely change throat heating; they help more as a power extractor (heat to power) than as a wall shield")
        # (5) the BAs making methods applied to building the throat
        seg = 0.05; circ = math.pi * (DT + 0.01); n_seg = math.ceil(circ / seg); t50 = next(r for r in M[cs]["seed_table"] if r["seed_mm"] >= 30)["time_to_50mm_h"] if False else None
        st = M[cs]["seed_table"]; t30 = min(st, key=lambda r: abs(r["seed_mm"] - 30))["time_to_50mm_h"]
        a_cu, a_bas = 17e-6, 3.9e-6; strain = (a_cu - a_bas) * (T0 - 300.0)
        r5 = {"seeded growth in a ported mold, 50 mm segments, ring of segments": dict(segments=n_seg, hours_per_batch=t30, segments_per_furnace_batch=dict(worst=4, mid=12, best=30)[cs], batches_for_one_ring=math.ceil(n_seg / dict(worst=4, mid=12, best=30)[cs]), k_W_mK=kb, ring_wall_mm=5.0),
              "multi-chamber growth (parallel furnaces) for one engine set (33 engines + spares)": dict(rings_needed=33 + 7, batch_hours=t30, furnace_batches=math.ceil(40 * n_seg / dict(worst=4, mid=12, best=30)[cs]), furnaces_for_one_month=math.ceil(math.ceil(40 * n_seg / dict(worst=4, mid=12, best=30)[cs]) * t30 / 720)),
              "vapor recapture / dosing (public arsenic-handling practice) keeps growth losses managed": dict(note="see growth results; the loss factor with the best option applies to material cost, not to the throat design"),
              "thermal-expansion mismatch of a BAs ring inside a copper-alloy jacket": dict(cte_cu_ppm=17.0, cte_bas_ppm=3.9, strain_pct_at_wall_temp=100 * strain, needs_compliant_layer=strain > 0.002, note="a rigid bond would crack the ring (0.8% strain); a floating ring with a compliant seat or a segmented ring is required"),
              "ring of segments: seams act as small thermal resistances": dict(seam_k_effect=M[cs]["tile_seams"][2]["k_with_seams"] / 333.2, note="through-wall heat flow is not blocked by seams; lateral spreading is reduced a little")}
        wb = wall(cs, opt="root / web lattice-core channels", kw=kb); r5["resulting throat (root channels, BAs wall)"] = row(wb, k_for_dT=kb, bas_margin_K=1200.0 - wb["Twg_K"])
        mods["5 the BAs making methods applied to building the throat"] = dict(rows=r5, public="PUBLIC: segmented ceramic nozzle inserts, ceramic-in-metal joints, arsenide crystal growth practice; the multi-chamber, recapture, ported-mold and seeded methods are the", note="a BAs throat ring is a buried or floating insert, never the pressure wall; growth time and mismatch decide feasibility")
        # (6) suction (): bleed the hot boundary layer through a porous throat wall
        r6 = {}
        for fr in (0.0, 0.002, 0.005, 0.01):
            qf = 1.0 / (1.0 + dict(worst=40.0, mid=120.0, best=300.0)[cs] * fr) if fr else 1.0
            w6 = wall(cs, opt="tree / vein channels"); Tw6 = c["Tcool"] + (w6["Twg_K"] - c["Tcool"]) * qf
            r6[f"suction {100*fr:.1f}% of the flow"] = dict(Twg_K=Tw6, heat_flux_cut_pct=100 * (1 - qf), wear_rate_x_plain=rec(Tw6), isp_cost_pct=100 * fr * dict(worst=1.0, mid=0.6, best=0.4)[cs], pump_load_x=1 + 8 * fr)
        mods["6 suction through a porous throat wall ()"] = dict(rows=r6, public="PUBLIC: boundary-layer suction (aircraft laminar flow control, hypersonic inlets) and porous-wall transpiration; the throat use with the channels is the", note="the bled gas must be dumped or recycled; the cost is a small thrust loss and extra pump load; the benefit is a thinner hot boundary layer")
        out[cs] = mods
    return out
def main:
    o = dict(public=dict(PUB, AT_derived_m2=AT, DT_derived_m=DT, AR_check=AR_chk, c_star=CST, hg_mid_kW_m2K=bartz_h(PUB["Pc"], DT) / 1e3, hc_base_kW_m2K=HCB / 1e3, Re_coolant=REC), nozzle=nozzle, throat=throat, system=system, instability=instability, heatshield=heatshield, coolants=coolants, goals=goals, fuels=fuels, priority=priority, clog_wear=clog_wear, neck_wear=neck_wear, throat_modules=throat_modules, parts=PARTS, pairings=PAIR)
    o["carry_forward"] = [dict(item="Swirl number, sheet melt-seal behaviour, jet-in-hole heating and magnet field at the throat ( modules)", why="all four are assumed; swirl thrust cost, seal-vs-growth race and the weakly ionized exhaust are first-order", test_later="cold-flow swirl rig, burn-through coupon with sheets in a hot-gas rig, seeded-plasma MHD rig"),
                          dict(item="Real throat wear rates and the wear map of a flown engine (not published)", why="wear direction is public (doghouse bulge into the chamber, hot-side recession); the rates are order-of-magnitude assumptions", test_later="cycled hot-gas rig with a measured throat insert; post-flight borescope and diameter checks"),
                          dict(item="Real engine wall temperatures, coolant channel geometry and materials (not published)", why="the baseline was calibrated so a Raptor-class engine works (it does fly); channel size, wall thickness and coolant velocity are assumed", test_later="subscale coupon in a hot-gas rig; instrumented throat insert"),
                          dict(item="Bartz heat-transfer coefficient accuracy (about +/-30%)", why="first-order correlation; worst / best bracket it", test_later="CFD / rig data"),
                          dict(item="BAs behaviour next to hot oxygen-rich or methane-rich gas, and thermal shock", why="decomposition above ~1200 K and oxidation are public chemistry; no test data on the material in this role", test_later="furnace and arc-jet coupons"),
                          dict(item="Re-entry heating profile, tile properties and gap heating", why="triangular pulse and silica-class properties assumed; real Starship values are not published here", test_later="arc-jet test of tile + spreading layer + sink"),
                          dict(item="Valve bandwidth for pulsed transpiration, MHD seeding, active combustion control", why="faster-than-wall-time-constant valves and seeded plasma are unproven at this scale", test_later="rig tests"),
                          dict(item="Export control (ITAR / EAR) for rocket-engine and thermal-protection work", why="rocket propulsion technology is on the US munitions list; the lawyer step must check before anything is shared", test_later="lawyer / export-control review (folder 07-export-control)")]
    json.dump(o, open(W + "/ck/rocket_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/rocket_results.json", 0o600); return o
if __name__ == "__main__":
    o = main; print("derived throat dia", round(DT, 3), "AR check", round(AR_chk, 1), "hg", round(bartz_h(PUB["Pc"], DT)), "hc", round(HCB))
    for cs in CS:
        t = o["throat"][cs]; print(cs, {k: (round(v["q_MW_m2"]), round(v["Twg_K"])) for k, v in t.items if not k.startswith("_")})
        print("  pc ceiling", {k: round(v, 2) for k, v in t["_pc_ceiling_x_of_300bar"].items})
        s = o["system"][cs]; print("  sys", round(s["regen_heat_MW"], 1), round(s["coolant_rise_K"]), round(s["heat_to_power_MW"], 2), round(s["pump_shaft_MW"], 1), round(s["mhd_power_MW"], 2), s["skirt_equilibrium_T_K"]["0.9"], round(s["light_channel_share_of_throat_flux"], 5))
        print("  tile", {k[:18]: (round(v["surface_peak_K"]), round(v["backface_peak_K"])) for k, v in o["heatshield"][cs].items})
