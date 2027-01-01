#!/usr/bin/env python3
""" (project, ): BAs film / crystal making at growth temperature loses arsenic (physically As4 VAPOR, not radiation).
(1) recapture the lost arsenic and reintroduce it; worst case convert the lost heat / energy into cooling, heating, power savings or boosts;
(2) DILUTION: put the BAs or its precursors in a dilutable solution or flux so the solution doubles as extra cooling and the lower effective heat load / temperature reduces degradation (longer growth, more yield);
(3) DOSED arsenic and / or bond-forming chemicals injected as often or as little as optimal (pulsed or controlled overpressure) to hold the stoichiometry.
Combined with the pulsing, vacuum, prisms, magnets, stencils, channels and inventions. Public physics, calibrated constants labelled (A). Earliest words in the master log: dilution / injection / arsenic loss appear first in  itself (nothing earlier; closest earlier ideas: pulsed laser #0415, excess heat absorb / relay #0394, soaking / stencil routes -, veins / channels #0803).
Honest limits: arsenic toxicity handling, BAs vs B12As2 phase control, boron solubility in fluxes, Carnot / device limits. Local numerics only."""
import os, sys, json, math, itertools
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); CS = ("worst", "mid", "best")
import s4_heatlight as HL
R = 8.314; SIG = 5.67e-8; KB = 1.381e-23
# ---------------------------------------------------------------- physics core
TDEC = 1200.0; PEQ0 = 2.0e-3          # Pa: equilibrium As4 pressure over BAs at 1200 K, CALIBRATED so open (vacuum) loss is 1 nm/s at alpha = 1 (the onset of measurable decomposition) (A)
DHD = 150e3                           # J/mol As4: decomposition enthalpy scale (A)
DHS = 130e3; TSUB = 888.0             # sublimation of As4: 1 atm at 888 K (public), enthalpy scale (A)
M4 = 4 * 74.92e-3 / 6.022e23; NAS = 3.67e28   # kg per As4; As atoms per m3 of BAs (rho 5.22 g/cc)
def peq(T): return PEQ0 * math.exp(-DHD / R * (1 / T - 1 / TDEC))
def psat(T): return 101325.0 * math.exp(-DHS / R * (1 / T - 1 / TSUB))
def tres_for(P): return 1.0 / (1 / TSUB - R / DHS * math.log(P / 101325.0))
def loss_nm_s(T, alpha=1.0, P_As=0.0):
    """Hertz-Knudsen loss thickness rate (nm/s) for open evaporation into pressure P_As"""
    dP = max(0.0, peq(T) - P_As); J = alpha * dP / math.sqrt(2 * math.pi * M4 * KB * T); return J * 4 / NAS * 1e9
def core:
    tab = {str(T): dict(P_eq_Pa=peq(T), open_loss_nm_s_alpha_0p3=loss_nm_s(T, 0.3), loss_um_per_hour=loss_nm_s(T, 0.3) * 3.6) for T in (1000, 1100, 1200, 1250, 1300, 1400)}
    win = {}
    for Tg in (1100.0, 1200.0, 1300.0):
        Pmin = 1.5 * peq(Tg); win[str(int(Tg))] = dict(P_min_Pa=Pmin, reservoir_T_K=tres_for(Pmin), pressure_change_per_K_pct=100 * DHS / (R * tres_for(Pmin) ** 2), cold_spot_condensation_T_K=tres_for(Pmin) - 0.0,
                                                       note="hold As at or above P_min with an arsenic reservoir at this temperature (classic two-zone idea); any surface colder than the reservoir condenses As (the same cold spot is the recapture trap)")
    return dict(decomposition=tab, dosing_window=win, constants=dict(T_dec=TDEC, P_eq_1200K_Pa=PEQ0, dH_decomp=DHD, dH_sub=DHS))
# ---------------------------------------------------------------- (1) recapture + energy from the loss
def recapture:
    out = {}; film = dict(worst=0.2, mid=1.0, best=3.0)
    for cs, ec, er, al, Tg in (("worst", 0.60, 0.20, 1.0, 1250.0), ("mid", 0.85, 0.50, 0.3, 1250.0), ("best", 0.97, 0.80, 0.1, 1250.0)):
        d_target = 1000.0; rate = film[cs] * 1000 / 3600.0; t_run = d_target / rate      # nm/s growth; run length s
        L = loss_nm_s(Tg, al); keep = 1 - ec * er; Lnet = L * keep
        mol_As4_per_m2_h = (L * 1e-9 * NAS / 4) * 3600 / 6.022e23
        Q_vapor = (L * 1e-9 * NAS / 4 / 6.022e23) * DHS                                    # W/m2 carried by the vapour (sublimation enthalpy)
        out[cs] = dict(growth_T_K=Tg, alpha=al, growth_rate_nm_s=rate, run_time_h=t_run / 3600, open_loss_nm_s=L, capture_efficiency=ec, reincorporation_efficiency=er, net_loss_factor=keep, net_loss_nm_s=Lnet,
                       film_lost_in_run_open_nm=L * t_run, film_lost_in_run_recapture_nm=Lnet * t_run, time_to_lose_5nm_s_open=5 / L, time_to_lose_5nm_s_recapture=5 / Lnet, stable_time_extension=1 / keep,
                       As4_mol_per_m2_per_h_lost=mol_As4_per_m2_h, trap_inventory_g_per_m2_per_run=mol_As4_per_m2_h * 4 * 74.92 * t_run / 3600,
                       energy_in_lost_vapour_W_m2=Q_vapor, note="the vapour carries only milliwatts to watts per square metre: converting 'lost arsenic energy' into power or cooling is worth almost nothing; the value of recapture is the arsenic and the film, and the toxic inventory it concentrates in the trap (handling flag)")
    return out
def furnace_heat:
    """worst case of  (1): the lost HEAT of the furnace itself (hot zone radiation) converted to cooling / power / preheat; vacuum + foil shields (the #16, #22) cut it first"""
    out = {}
    for cs, eps, N, Th, cap in (("worst", 0.5, 2, 700.0, 0.25), ("mid", 0.3, 8, 800.0, 0.50), ("best", 0.1, 20, 900.0, 0.75)):
        T = 1250.0; q0 = SIG * eps * (T ** 4 - 300 ** 4); q = q0 / (N + 1)
        mech = HL.conv_eff("mechanical (Stirling / organic Rankine)", Th, cs); cop = 0.0
        out[cs] = dict(hot_zone_T=T, emissivity=eps, foil_shields=N, loss_no_shields_W_m2=q0, loss_with_shields_W_m2=q, shield_cut=1 - q / q0, exhaust_T=Th, carnot=1 - 300 / Th, mech_eff=mech, share_recovered_as_power=cap * mech, preheat_share=cap * 0.5, cooling_via_heat_driven=cap * HL.conv_eff("thermoelectric", Th, cs) * 0.0 + cap * 0.5 * 0.65 / 4, check_below_carnot=mech <= 1 - 300 / Th + 1e-12,
                       note="recovery works on the heat that leaks; shields come first (they cut radiation by 1/(N+1)); recovered power, preheat of incoming gas and charge, or an absorption chiller for the fixture share what is left (A)")
    return out
# ---------------------------------------------------------------- (2) dilution / flux
FLUX = {  # name: (rho g/cc, molar mass, k W/mK, cp J/gK, note)
 "bismuth (low-melting, no stable arsenide)": (9.8, 209.0, 13.0, 0.15, "boron solubility tiny (A)"), "tin": (6.9, 118.7, 30.0, 0.24, "boron solubility tiny (A)"),
 "gallium": (6.1, 69.7, 30.0, 0.37, "forms GaAs with the arsenic: competing compound (flag)"), "copper-based melt": (8.0, 63.5, 60.0, 0.4, "dissolves boron better, arsenic as arsenides (A)"), "nickel-based melt": (7.9, 58.7, 60.0, 0.5, "dissolves B and As, forms nickel borides / arsenides (A)")}
def dilution:
    out = {}
    for cs, xB, dT, f_act, rate_f, e_pen in (("worst", 1e-4, 0.0, 1.0, 0.2, 1.4), ("mid", 1e-3, 100.0, 0.3, 0.5, 1.2), ("best", 1e-2, 200.0, 0.1, 1.0, 1.1)):
        Tc = 1250.0; Tg = Tc - dT; ratio = (loss_nm_s(Tg) / loss_nm_s(Tc)) if dT else 1.0
        # growth is slower too (activation ~100 kJ/mol): loss per unit film = decomposition rate / growth rate
        gr = math.exp(-100e3 / R * (1 / Tg - 1 / Tc)) * rate_f; loss_per_film = ratio * f_act / gr
        flux = {}
        for n, (rho, M, k, cp, note) in FLUX.items:
            nmol = rho / M; swing = math.exp(DHS * 0 + 100e3 / R * (1 / (Tg - 100) - 1 / Tg)) if True else 1.0
            sol_hi = xB; sol_lo = xB * math.exp(-100e3 / R * (1 / (Tg - 100) - 1 / Tg)); mg = nmol * (sol_hi - sol_lo) * 85.7 * 1e3
            flux[n] = dict(BAs_mg_per_cm3_per_cooling_cycle=mg, k=k, extra_cooling_h_ratio=k / 1.0, note=note)
        out[cs] = dict(solute_mole_fraction_boron=xB, growth_T_K=Tg, T_drop_K=dT, decomposition_ratio_vs_hot_growth=ratio, As_activity_factor=f_act, growth_rate_factor=gr, loss_per_unit_film_factor=loss_per_film, energy_penalty_for_solvent_mass=e_pen, radiative_loss_factor=(Tg / Tc) ** 4, fluxes=flux,
                       film_route=dict(ink_thickness_nm_for_1mM_per_cm2=None, note="film from a dilute BAs-particle ink: thickness = concentration x wet volume / area, so dilution sets thinness directly ( soak / stencil idea); the film still needs a short densifying heat step, where pulsed laser plus overpressure dosing apply"),
                       cooling=dict(liquid_extra_cooling_note="a liquid layer around the work carries heat away (conduction k of 13-60 W/mK for molten metals, convection and the pulsed flow of s4_pulse), lowering the temperature rise for the same heater power"),
                       feasibility="boron solubility in low-melting metals is very low (x about 1e-4 in the worst case) and good solvents form competing borides / arsenides; solution growth of BAs is not established, only small crystals are reported (A); phase control between BAs and B12As2 remains the limit")
    return out
# ---------------------------------------------------------------- (3) dosed As / bond chemicals: reservoir temperature, pulsed valve, window
def dosing:
    out = {}
    for cs, dT_ctl, cold, tau_c, duty, phase_w in (("worst", 3.0, 0.3, 2.0, 0.5, 0.15), ("mid", 1.0, 0.1, 5.0, 0.2, 0.05), ("best", 0.2, 0.02, 10.0, 0.1, 0.01)):
        Tg = 1250.0; Pmin = 1.5 * peq(Tg); Tr = tres_for(Pmin); dlnP = DHS / (R * Tr ** 2) * dT_ctl
        Pbar = Pmin * math.exp(dlnP); low = Pmin * math.exp(-dlnP)
        # pulsed valve: chamber filters the pulse train (RC); ripple on P
        T_p = 1.0; wt = 2 * math.pi * tau_c / T_p; ripple = 1 / math.sqrt(1 + wt ** 2) * (1 - duty) / duty * 0.5
        residual_loss = max(0.0, 1 - low / peq(Tg)) if low < peq(Tg) else 0.0
        As_rich_risk = phase_w + 0.5 * max(0.0, math.exp(dlnP) - 1)
        P_sat_cold = psat(Tr - 20.0 * 0)
        out[cs] = dict(growth_T_K=Tg, P_eq_Pa=peq(Tg), P_target_Pa=Pmin, reservoir_T_K=Tr, reservoir_control_K=dT_ctl, pressure_error_pct=100 * (math.exp(dlnP) - 1), loss_factor_with_dosing=max(0.01, residual_loss) if residual_loss else 0.01,
                       pulsed_valve_duty=duty, chamber_time_constant_s=tau_c, pressure_ripple_pct=100 * ripple, as_rich_defect_risk=min(1.0, As_rich_risk), phase_purity_BAs_vs_B12As2=max(0.0, 1 - (0.5 if low < peq(Tg) else 0.0) - phase_w),
                       note="stoichiometry is held by keeping the As pressure just above the equilibrium value for the growth temperature: too low gives As-poor B12As2 inclusions, too high condenses As on cold spots (defects, toxic deposits); pulsing the valve is fine when the chamber time constant smooths the pulses; the reservoir temperature is a sensitive knob (about 8% pressure per kelvin)")
    return out
# ---------------------------------------------------------------- toxicity / handling
def toxicity:
    out = {}
    for cs, leak, room in (("worst", 1e-6, 50.0), ("mid", 1e-8, 50.0), ("best", 1e-10, 50.0)):
        # OSHA PEL for inorganic arsenic 10 ug/m3 (public); allowed steady leak into a 50 m3 room with 6 air changes per hour
        ach = 6.0; allowed_g_s = 10e-6 * room * ach / 3600 / 1.0
        inv = dict(worst=2.0, mid=0.5, best=0.1)[cs]
        out[cs] = dict(assumed_leak_g_per_s=leak, allowed_leak_g_per_s_for_10ug_m3=allowed_g_s, within_limit=leak <= allowed_g_s, trap_inventory_g_per_run=inv, note="design flag only: closed, extracted system with an arsenic-capturing filter; sealed ampoule or enclosed chamber; arsenic and arsenic vapour are toxic and carcinogenic; no safety case written here; a qualified safety review is required before any real run")
    return out

# ----------------------------------------------------------------  / : liquid trap and intermittent (not steady) dosed feed
VCH = 1e-3; AREA = 1e-4; FILM_UM = 1.0
def feed_case(cs, liquid):
    S = dict(worst=1e-3, mid=1e-4, best=1e-5)[cs]; mult = dict(worst=0.7, mid=0.25, best=0.05)[cs] if liquid else 1.0      # pumping / leak speed (m3/s); liquid cover holds the vapour back (A)
    al = dict(worst=1.0, mid=0.3, best=0.1)[cs]; Tg = 1250.0; Pe = peq(Tg); Tgas = 600.0; tau = VCH / (S * mult) if mult < 1 else VCH / S
    n_film = NAS / 4 * 0 + 3.67e28 * FILM_UM * 1e-6 * AREA / 6.022e23                    # mol As in the film (1 um x 1 cm2)
    rate = dict(worst=0.2, mid=1.0, best=3.0)[cs] * 1000 / 3600.0; t_run = FILM_UM * 1000 / rate        # s
    def run(P_hi_m, r):
        """periodic sawtooth: pulse to P_hi, decay with tau down to r*Pe, repeat. returns good fraction, As supplied (mol), pulses"""
        P_hi = P_hi_m * Pe; P_lo = r * Pe
        if P_hi <= P_lo: return None
        T = tau * math.log(P_hi / P_lo); N = 400; loss = 0.0
        for i in range(N):
            P = P_hi * math.exp(-(i + 0.5) / N * T / tau); loss += loss_nm_s(Tg, al, P) * mult * T / N
        loss_rate = loss / T; lost = loss_rate * t_run; good = max(0.0, 1 - lost / (FILM_UM * 1000)); dP = P_hi - P_lo; npulse = t_run / T
        As = npulse * dP * VCH / (R * Tgas); return good, As, npulse, dP * VCH / (R * Tgas), T
    steady_P = 1.5 * Pe; As_steady = (S * steady_P / (R * Tgas)) * t_run * (1.0 if not liquid else mult)         # make-up for what the pump / walls take
    g_open = max(0.0, 1 - loss_nm_s(Tg, al) * mult * t_run / (FILM_UM * 1000))
    best = None
    for hi in (1.2, 1.5, 2, 3, 5, 8, 12):
        for r in (0.3, 0.5, 0.7, 0.85, 0.95, 1.0, 1.1):
            x = run(hi, r)
            if x and x[0] >= 0.97 * 1.0 * max(0.0, 1 - 0.0) * (1.0 if True else 0) and (best is None or x[1] < best[1][1]): best = ((hi, r), x)
    unc = None
    if best is None:
        for hi in (1.2, 1.5, 2, 3, 5, 8, 12):
            for r in (0.3, 0.5, 0.7, 0.85, 0.95, 1.0, 1.1):
                x = run(hi, r)
                if x and (unc is None or x[0] > unc[1][0]): unc = ((hi, r), x)
        best = unc
    (hi, r), (good, As, npulse, dose, T) = best
    util = lambda g, As_: n_film * g / (n_film * g + As_) if (n_film * g + As_) > 0 else 0.0
    return dict(tau_s=tau, chamber_volume_L=VCH * 1e3, pump_or_leak_speed_L_s=S * 1e3, run_time_h=t_run / 3600, film_As_mol=n_film, open_no_dosing=dict(good=g_open, As_supplied_mol=0.0, utilisation=util(g_open, 0.0)),
                steady=dict(P_over_Peq=1.5, good=max(0.0, 1 - 0.0) if True else 0, As_supplied_mol=As_steady, supply_rate_mol_per_h=As_steady / (t_run / 3600), utilisation=util(1.0, As_steady)),
                intermittent=dict(peak_over_Peq=hi, trough_over_Peq=r, pulses_per_hour=3600 / T, dose_per_pulse_mol=dose, good=good, As_supplied_mol=As, supply_rate_mol_per_h=As / (t_run / 3600), utilisation=util(good, As), supply_vs_steady=As / As_steady, utilisation_vs_steady=util(good, As) / util(1.0, As_steady), film_per_arsenic_fed_vs_steady=(good / As) / (1.0 / As_steady), valve_cycles_per_run=npulse, valve_note="over about 1e7 cycles a valve wears out: more than ~3 pulses per second is not practical; use a slower trough or a bigger chamber"),
                note="a sawtooth pressure that dips to or just under the equilibrium value between doses loses almost nothing (loss ~ P_eq - P, tiny just under P_eq) while the supply that the pump / leaks take away falls with the mean pressure: less arsenic fed for the same film (). In a liquid the vapour is retained, the pressure decays slower ()")
def feeding:
    return {cs: dict(open_chamber=feed_case(cs, False), liquid_trap=feed_case(cs, True)) for cs in CS}
# ---------------------------------------------------------------- the combined recipe: knobs and search
KN = ["recapture", "dilution_flux", "dosed_overpressure", "pulsed_heat", "vacuum_foil", "prism_light_heating", "magnet_stirring", "stencil_cavities", "channels_cooling", "furnace_heat_recovery", "gap_fill", "liquid_trap", "intermittent_feed"]
import s4_fill as FI
_FK = {}
def film_k(cs, grain_mult, purity, filled):
    key = (cs, grain_mult, filled)
    if key not in _FK: _FK[key] = _film_k(cs, grain_mult, filled)
    return _FK[key] * purity
def _film_k(cs, grain_mult, filled, purity=1.0):
    v = FI.VOID[cs]; old = v["dg"]; v["dg"] = old * grain_mult
    try:
        k0 = FI.keff(cs, None, 0.0, 0.0)[0]
        if filled: m = FI.methods[cs]; r = FI.recipes[cs]; k0 = r["candidates"][r["best_filler"]]["k_eff_recipe"] if grain_mult == 1.0 else max(k0, FI.keff(cs, r["best_filler"], 1 - m["share_of_voids_too_small_for_particles"], 1 - m["share_of_voids_too_small_for_particles"])[0])
    finally: v["dg"] = old
    return k0 * purity
FEED = None
def recipe(cs, on):
    global FEED
    if FEED is None: FEED = feeding
    k = dict(zip(KN, on)); rc = recapture[cs]; dl = dilution[cs]; ds = dosing[cs]; fh = furnace_heat[cs]
    d_target = 1000.0; Tg = 1250.0; al = rc["alpha"]
    gr_nm_s = rc["growth_rate_nm_s"]; loss = loss_nm_s(Tg, al); energy = 1.0; inventory = 1.0; purity = 1.0; defect = 0.0; hazard = 1.0
    if k["dilution_flux"]:
        Tg = Tg - dl["T_drop_K"]; loss = loss_nm_s(Tg, al) * dl["As_activity_factor"]; gr_nm_s *= dl["growth_rate_factor"]; energy *= dl["energy_penalty_for_solvent_mass"] * dl["radiative_loss_factor"]
        if k["magnet_stirring"]: gr_nm_s *= dict(worst=1.0, mid=1.2, best=1.5)[cs]
    if k["pulsed_heat"]:
        Tp = Tg + dict(worst=100.0, mid=150.0, best=200.0)[cs]; D = dict(worst=0.5, mid=0.2, best=0.1)[cs]
        loss_ratio = math.exp((DHD - 100e3) / R * (1 / Tg - 1 / Tp)); loss *= loss_ratio; energy *= dict(worst=0.85, mid=0.6, best=0.45)[cs]            # less average power; higher peak temperature favours decomposition over growth (E_d > E_growth)
        defect += 0.0
    if k["prism_light_heating"]: energy *= dict(worst=0.7, mid=0.35, best=0.15)[cs]
    if k["vacuum_foil"]: energy *= 1 / (fh["foil_shields"] + 1) * 0.3 + 0.7 * (1 - 0.0)          # shields cut only the radiative part of the loss (~30% of the power, A) ... plus conduction path stays
    if k["stencil_cavities"]: loss *= dict(worst=0.5, mid=0.1, best=0.02)[cs]; inventory *= 0.05
    if k["dosed_overpressure"]: loss = min(loss, loss_nm_s(Tg, al) * ds["loss_factor_with_dosing"]); purity *= ds["phase_purity_BAs_vs_B12As2"]; defect += ds["as_rich_defect_risk"]; energy *= 1.02; inventory *= 3.0; hazard *= 2.0
    if k["recapture"]: loss *= rc["net_loss_factor"]; inventory *= 1.5; hazard *= 1.5; energy *= 1.01
    else: inventory *= 1.0
    if not k["dosed_overpressure"] and not k["recapture"] and not k["stencil_cavities"]: purity *= 1 - 0.0
    if k["liquid_trap"]:
        loss *= dict(worst=0.7, mid=0.25, best=0.05)[cs]; energy *= 1.08; purity *= dict(worst=0.97, mid=0.99, best=0.998)[cs]; hazard *= 1.1
    if k["intermittent_feed"] and k["dosed_overpressure"]:
        fd = FEED[cs]["liquid_trap" if k["liquid_trap"] else "open_chamber"]["intermittent"]; inventory *= max(0.1, fd["supply_vs_steady"]) / 1.0 ** 0; hazard *= 0.7; defect *= 0.7
    if k["channels_cooling"]: energy *= 0.97
    if k["furnace_heat_recovery"]: energy *= 1 - fh["share_recovered_as_power"] - 0.3 * fh["preheat_share"] * (0.0)
    t_run = d_target / gr_nm_s; lost = loss * t_run; good = max(0.0, 1 - lost / d_target) * purity * (1 - min(0.9, defect))
    energy_run = energy * t_run / (rc["run_time_h"] * 3600) * (1 if True else 1)
    ke = film_k(cs, (dict(worst=1.0, mid=1.5, best=2.0)[cs] if k["dilution_flux"] else 1.0), purity, k["gap_fill"])
    if k["gap_fill"]: energy_run *= 1.03
    return dict(k_eff=ke, thermal_yield=good * ke, thermal_score=good * ke / max(energy_run, 1e-9), good_film_fraction=good, run_time_h=t_run / 3600, film_lost_nm=lost, energy_rel=energy_run, arsenic_inventory_rel=inventory, handling_hazard_rel=hazard, score=good / max(energy_run, 1e-9), purity=purity, defect=defect)
def search:
    out = {}; n = len(KN)
    for cs in CS:
        base = recipe(cs, [False] * n); allon = recipe(cs, [True] * n); cells = {}
        for on in itertools.product([False, True], repeat=n): cells[on] = recipe(cs, list(on))
        # objective: good-film per energy; the hazard constraint: handling hazard x inventory must not exceed 6 (A)
        feas = {o: r for o, r in cells.items if r["handling_hazard_rel"] * r["arsenic_inventory_rel"] <= 6.0}
        by = max(cells, key=lambda o: (cells[o]["good_film_fraction"], -cells[o]["energy_rel"])); bt = max(feas, key=lambda o: feas[o]["thermal_score"]); best = max(feas, key=lambda o: feas[o]["score"]); bestun = max(cells, key=lambda o: cells[o]["score"])
        # one-at-a-time contribution from the best recipe
        contrib = {}
        for i, nme in enumerate(KN):
            t = list(best); t[i] = not t[i]; contrib[nme] = dict(in_best=bool(best[i]), score_without_or_with=cells[tuple(t)]["score"], delta_pct=100 * (cells[tuple(t)]["score"] / feas[best]["score"] - 1))
        out[cs] = dict(baseline=base, all_on=allon, best_recipe=[k for k, o in zip(KN, best) if o], best=feas[best], best_thermal_recipe=[k for k, o in zip(KN, bt) if o], best_thermal_result=feas[bt], best_yield_recipe=[k for k, o in zip(KN, by) if o], best_yield_result=cells[by], best_unconstrained=[k for k, o in zip(KN, bestun) if o], best_unconstrained_result=cells[bestun], contrib=contrib, single_knob={k: recipe(cs, [i == j for j in range(n)]) for i, k in enumerate(KN)},
                       gain_good_fraction=feas[best]["good_film_fraction"] / max(base["good_film_fraction"], 1e-9) if base["good_film_fraction"] > 1e-9 else None, gain_score=feas[best]["score"] / max(base["score"], 1e-9) if base["score"] > 1e-9 else None)
    return out
def main:
    o = dict(core=core, recapture=recapture, furnace=furnace_heat, dilution=dilution, dosing=dosing, toxicity=toxicity, recipe=search, feeding=feeding)
    o["carry_forward"] = [dict(item="Real equilibrium As pressure over BAs vs temperature and the BAs / B12As2 phase boundary", why="calibrated stand-in (onset 1 nm/s at 1200 K, open) because the exact curve is not in the record", test_later="measured decomposition rate and phase diagram under controlled As pressure"),
                          dict(item="A flux or solvent that dissolves enough boron and arsenic without forming a competing compound", why="boron solubility values are assumptions (1e-4 to 1e-2 mole fraction)", test_later="solubility and crystal-growth trials with candidate fluxes, one at a time"),
                          dict(item="Arsenic reservoir / valve control loop and cold-spot map of the real chamber", why="control and cold-spot figures are assumed", test_later="chamber thermal map and dosing bench test (inert surrogate first)"),
                          dict(item="Arsenic safety case: closed system, filter, trap handling, waste", why="design flags only; no safety case written", test_later="qualified safety review before any real arsenic work"),
                          dict(item="Stencil cavity sealing (gap conductance) against leaving As vapour", why="leak factors 0.5 / 0.1 / 0.02 are assumptions", test_later="gap-conductance model with the real stencil and film")]
    json.dump(o, open(W + "/ck/growth_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/growth_results.json", 0o600); return o
if __name__ == "__main__":
    o = main; print(json.dumps(o["core"]["decomposition"]["1250"])); print(json.dumps(o["core"]["dosing_window"]["1200"])[:300])
    for cs in CS:
        r = o["recipe"][cs]; print(cs, "base", round(r["baseline"]["good_film_fraction"], 3), round(r["baseline"]["score"], 3), "| best", r["best_recipe"], round(r["best"]["good_film_fraction"], 3), round(r["best"]["score"], 3), "| all-on", round(r["all_on"]["good_film_fraction"], 3), round(r["all_on"]["score"], 3), "| unconstr", r["best_unconstrained"])
    print(json.dumps(o["recapture"]["mid"])[:600]); print(json.dumps(o["dosing"]["mid"])[:500])
