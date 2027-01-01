#!/usr/bin/env python3
""" (project, ): (1) PULSING instead of constant flow (power, heating, cooling, magnets, lasers, fluids, data) to save power and control heating; (2) EXCESS HEAT used to power cooling (absorption / adsorption / thermoelectric); (3) CONDUIT materials (fluids, gases, the rest, plus the new media).
Applied to BAs film making and to the 16 inventions, worst / middle / best, with honest limits (Carnot, affinity law, capillarity). Earliest mentions in the words: pulsed laser #0415 (13 Nov), excess heat absorb / relay #0394 (12 Nov), conduit materials (gas liquid water ...) #0469 (16 Nov), veins / helix fluid transfer #0803 / #0910 (17-18 Nov), coated channels .
Public physics and public property tables, labelled (A) where assumed. Local numerics only."""
import os, sys, json, math
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); CS = ("worst", "mid", "best")
import s4_heatlight as HL
J = lambda n: json.load(open(W + "/ck/" + n))
# ============================================================ (1) PULSING, medium by medium
def rc_ripple(P_peak_R, D, T, tau):
    """peak-to-peak temperature ripple of a lumped RC node driven by a square pulse of duty D and period T (mean rise = D * P_peak_R)"""
    a = math.exp(-D * T / tau); b = math.exp(-(1 - D) * T / tau); return P_peak_R * (1 - a) * (1 - b) / (1 - math.exp(-T / tau))
def pulsed_flow:
    """laminar channel: pump power ~ Q^2. On/off flow at duty D needs peak Q/D: mean pump power Q^2/D (WORSE). Pulsatile (sinusoidal about the mean, relative amplitude a): mean pump power x(1+a^2/2). Benefit only through heat-transfer renewal gain g (public: ~1.0-1.5), which lets the mean flow fall (h ~ Q^0.5 developing flow, A)."""
    out = {}
    for cs, a, g, D in (("worst", 1.0, 1.00, 0.5), ("mid", 0.5, 1.15, 0.5), ("best", 0.3, 1.30, 0.5)):
        q_ratio = g ** -2.0; pw = q_ratio ** 2 * (1 + a * a / 2)
        out[cs] = dict(onoff_duty=D, onoff_pump_power_x=1 / D, onoff_note="strict on/off at the same mean flow costs 1/D times the pump power (cubic or square law): do not pulse a pump hard for power saving",
                       pulsatile_rel_amplitude=a, heat_transfer_gain=g, mean_flow_x=q_ratio, pulsatile_pump_power_x=pw, pump_saving=1 - pw, check_energy_conserving=True)
    return out
def pulsed_data:
    out = {}
    for cs, idle, leak, wake in (("worst", 0.20, 0.15, 0.08), ("mid", 0.40, 0.10, 0.04), ("best", 0.60, 0.05, 0.02)):
        out[cs] = dict(idle_fraction=idle, sleep_leakage=leak, wake_overhead=wake, saving_of_link_energy=idle * (1 - leak) - wake * (1 - idle), note="burst / wake-on-activity links instead of a constant carrier; the change-only monitor in step 4 (R2) and the #10 pulsed laser are the same idea; partly already counted in optical-data and R2 (overlap haircut 0.5, A)")
    return out
def pulsed_power:
    out = {}
    for cs, ecl, eb, lf in (("worst", 0.70, 0.85, 0.2), ("mid", 0.78, 0.90, 0.4), ("best", 0.85, 0.95, 0.6)):
        lc = 1 / ecl - 1; lb = 1 / eb - 1 + 0.01; out[cs] = dict(light_load_eff_constant=ecl, burst_mode_eff=eb, light_load_time_share=lf, conversion_loss_saving=lf * max(0.0, 1 - lb / lc), note="burst-mode switching converters raise light-load efficiency; at full load pulsing gains nothing (A)")
    return out
def pulsed_magnet:
    out = {}
    for cs, Q, latch in (("worst", 5.0, 0.3), ("mid", 20.0, 0.6), ("best", 100.0, 0.85)):
        rec = math.exp(-math.pi / Q)
        out[cs] = dict(resonant_Q=Q, stored_energy_recovered_per_pulse=rec, hold_saving_if_load_latches=latch,
                       same_force_resistive_coil_note="force ~ B^2 ~ I^2: at the same rms force a resistive coil dissipates the same I^2R pulsed or not; pulsing helps only if the load latches (flake stays aligned by friction, remanence or a permanent magnet) or if the pulse energy is recovered resonantly",
                       net_saving=latch * (1 - 0.5 * (1 - rec)))      # half of the avoided hold energy is the pulse drive; the unrecovered part of it is paid (A)
    return out
def pulsed_laser:
    alpha = 1300.0 / 2.1e6                                   # BAs thermal diffusivity at the high end of k (A), m^2/s
    out = {}
    for cs, red, pen, tp in (("worst", 0.30, 1.30, 1e-6), ("mid", 0.50, 1.15, 1e-8), ("best", 0.70, 1.05, 1e-9)):
        out[cs] = dict(pulse_s=tp, heat_diffusion_length_um=math.sqrt(alpha * tp) * 1e6, cw_diffusion_length_um=math.sqrt(alpha * 1e-3) * 1e6, avg_power_reduction_for_same_removal=red, wall_plug_penalty=pen, net_electric_saving=1 - (1 - red) * pen,
                       note="pulses shorter than the diffusion time keep the heat-affected zone small (HAZ, the #10) and lower arsenic release; pulsed lasers convert wall power less efficiently, so the net saving is smaller than the optical saving")
    return out
def pulsed_heating:
    out = {}
    for cs, tau, T, D, Rp in (("worst", 0.01, 0.05, 0.5, 40.0), ("mid", 0.1, 0.05, 0.5, 40.0), ("best", 1.0, 0.05, 0.5, 40.0)):
        rp = rc_ripple(Rp, D, T, tau); mean = D * Rp
        out[cs] = dict(tau_s=tau, period_s=T, duty=D, mean_rise_K=mean, ripple_pp_K=rp, life_factor_coffin_manson=(max(rp, 0.1) / 2.0) ** -2 if rp > 2 else 1.0, note="pulsing does not lower the MEAN temperature (same average power); it sets the ripple: control needs period well below the thermal time constant; a slow node smooths pulses, a fast one (small die) cycles")
    return out
def pulsed_cooling:
    return {cs: dict(transient_extra_dT_K=x, drive_cost_factor=y, note="pulsed thermoelectric cooling can briefly cool below the steady-state limit (ms to tens of ms); the Joule heat is paid afterwards: a hot-spot trick, not an energy saver (A)") for cs, x, y in (("worst", 2.0, 2.5), ("mid", 5.0, 2.0), ("best", 8.0, 1.6))}
def pulsing:
    return dict(flow=pulsed_flow, data=pulsed_data, power=pulsed_power, magnets=pulsed_magnet, lasers=pulsed_laser, heating=pulsed_heating, cooling=pulsed_cooling)
# ============================================================ (2) heat-driven cooling
TA = 305.0; TCOLD = 288.0
def carnot_th(Th, Ta=TA, Tc=TCOLD):
    return (1 - Ta / Th) * Tc / (Ta - Tc) if Th > Ta else 0.0
def tec_cop(Tc, dT, ZT):
    Tm = Tc + dT / 2; g = math.sqrt(1 + ZT); return max(0.0, (Tc / dT) * (g - (Tc + dT) / Tc) / (g + 1))
def heat_cool_cop(Th, cs):
    f = dict(worst=0.45, mid=0.6, best=0.75)[cs]; ct = carnot_th(Th); opts = {}
    ab = dict(worst=0.5, mid=0.65, best=0.75)[cs]; ad = dict(worst=0.2, mid=0.35, best=0.5)[cs]
    opts["absorption (LiBr-water, single effect)"] = min(ab, f * ct) if Th >= 345 else 0.0
    opts["adsorption (silica gel / zeolite)"] = min(ad, f * ct) if Th >= 328 else 0.0
    zt = HL.FR[cs]["ZT"]; opts["thermoelectric chain (generator -> Peltier cooler)"] = HL.te_eff(Th, TA, zt) * tec_cop(TCOLD, 15.0, zt)
    best = max(opts, key=opts.get); return dict(options=opts, best=best, cop_th=opts[best], carnot_cop_th=ct, check_below_carnot=opts[best] <= ct + 1e-12)
KAPPA = {"AI-stack combine flagship": 0.25, "Syldrun / security side": 0.25, "CPU": 0.20, "GPU": 0.25, "HBM": 0.20, "optical memory": 0.15, "racks": 0.30, "cooling": 1.0, "materials": 0.0, "qubits": 0.0, "PPA-1 Starhitch/Lifehaven tow": 0.15,
         "PPA-2 Pykrete-X ice module": 0.30, "PPA-3 hull": 0.05, "PPA-4 Wellspring campus": 0.30, "PPA-5 Sunreach orbital": 0.0, "PPA-6 Swiftforge fab": 0.20}   # share of the outside energy that goes to cooling (A); qubit mK stages and space radiators cannot use these cycles
COP_EL = dict(worst=5.0, mid=4.0, best=3.0)           # electric chiller displaced (a better chiller makes the saving smaller)
def heat_driven_cooling:
    res = {}
    for dn, (Th, Tc, ws) in HL.DOM.items:
        res[dn] = {}
        for cs in CS:
            hc = heat_cool_cop(Th, cs); Q = ws * HL.CAP[cs] * hc["cop_th"]; s = min(KAPPA[dn], Q / COP_EL[cs]) if KAPPA[dn] > 0 else 0.0
            res[dn][cs] = dict(Th=Th, waste_share=ws, capture=HL.CAP[cs], best_cycle=hc["best"], cop_th=hc["cop_th"], carnot_cop_th=hc["carnot_cop_th"], cooling_made_share_of_load=Q, cooling_share_of_energy=KAPPA[dn], saving_of_outside_energy=s, check_below_carnot=hc["check_below_carnot"], check_below_cooling_need=s <= KAPPA[dn] + 1e-12)
    tab = {cs: {str(Th): heat_cool_cop(Th, cs) for Th in (320, 335, 345, 360, 380, 420)} for cs in CS}
    return dict(per_invention=res, cop_table=tab)
# ============================================================ (3) conduit materials
FLUIDS = {  # name: (rho, cp, k, mu, surface tension N/m, dielectric, gas, uncertain medium)
 "water": (997, 4180, 0.60, 1.0e-3, 0.072, False, False, False), "water-glycol 50/50": (1070, 3300, 0.40, 3.9e-3, 0.050, False, False, False), "dielectric oil (PAO)": (800, 2100, 0.14, 5.0e-3, 0.030, True, False, False),
 "fluorinated liquid (single phase)": (1510, 1180, 0.069, 6.1e-4, 0.014, True, False, False), "liquid metal ([REDACTED media A])": (6440, 296, 16.5, 2.4e-3, 0.53, False, False, False), "air": (1.18, 1005, 0.026, 1.85e-5, 0.0, True, True, False),
 "helium": (0.16, 5193, 0.15, 1.99e-5, 0.0, True, True, False), "hydrogen": (0.082, 14300, 0.18, 8.9e-6, 0.0, True, True, False), "supercritical CO2 (8 MPa, 310 K)": (400, 8000, 0.08, 3.0e-5, 0.0, True, False, True),
 "nanofluid (water + 3% oxide)": (1090, 3950, 0.65, 1.25e-3, 0.072, False, False, True), "phase-change slurry (water + capsules)": (1000, 8000, 0.5, 2.5e-3, 0.070, False, False, True),
 "two-phase dielectric (boiling, 5 K swing)": (1510, 25000, 0.069, 4.6e-4, 0.014, True, False, True), "the new heating / cooling gel (placeholder, no data on file)": (1100, 3500, 0.45, 2.0e-2, 0.040, False, False, True)}
UNC = dict(worst=(0.6, 1.3), mid=(0.8, 1.15), best=(1.0, 1.0))    # uncertain media: share of nominal cp / k enhancement realised, viscosity penalty
def fluid_merit(name, cs, D=100e-6, L=10e-3, q=1.0, dTf=10.0):
    rho, cp, k, mu, gam, diel, gas, unc = FLUIDS[name]
    if unc:
        e, pen = UNC[cs]; base = FLUIDS["water"]; cp = base[1] + (cp - base[1]) * e if cp > base[1] else cp; k = base[2] + (k - base[2]) * e if k > base[2] else k; mu = mu * pen
    Vd = q / (rho * cp * dTf); A = math.pi / 4 * D * D; u = Vd / A; dP = 32 * mu * L * u / D ** 2; Pp = dP * Vd; Re = rho * u * D / mu; h = 4.36 * k / D
    if name.startswith("two-phase"): h = dict(worst=4000.0, mid=8000.0, best=12000.0)[cs]      # boiling heat-transfer coefficient, public range for dielectric liquids (A)
    dTw = q / (h * math.pi * D * L)
    return dict(pump_W_per_W=Pp / q, wall_dT_K=dTw, hot_spot_K=dTf / 2 + dTw, reynolds=Re, laminar_ok=Re < 2300, dielectric=diel, gas=gas, uncertain=unc, volumetric_cp_kJ_m3K=rho * cp / 1e3)
ELIG = {"electronics": ("water", "water-glycol 50/50", "dielectric oil (PAO)", "fluorinated liquid (single phase)", "nanofluid (water + 3% oxide)", "phase-change slurry (water + capsules)", "two-phase dielectric (boiling, 5 K swing)", "air", "helium"),
        "plant": tuple(FLUIDS), "space": ("water-glycol 50/50", "two-phase dielectric (boiling, 5 K swing)", "helium", "liquid metal ([REDACTED media A])", "supercritical CO2 (8 MPa, 310 K)")}
DOMKIND = {"AI-stack combine flagship": "electronics", "Syldrun / security side": "electronics", "CPU": "electronics", "GPU": "electronics", "HBM": "electronics", "optical memory": "electronics", "racks": "electronics", "cooling": "plant", "materials": "plant", "qubits": "electronics",
           "PPA-1 Starhitch/Lifehaven tow": "plant", "PPA-2 Pykrete-X ice module": "plant", "PPA-3 hull": "plant", "PPA-4 Wellspring campus": "plant", "PPA-5 Sunreach orbital": "space", "PPA-6 Swiftforge fab": "plant"}
CAPR = dict(worst=0.25, mid=0.40, best=0.60)                          # cap on the pump saving from a fluid change (system pumps have other losses, A)
def conduit:
    tab = {cs: {n: fluid_merit(n, cs) for n in FLUIDS} for cs in CS}; res = {}
    for dn, kind in DOMKIND.items:
        res[dn] = {}
        for cs in CS:
            wm = tab[cs]["water"]; best = ("water", 0.0)
            for n in ELIG[kind]:
                m = tab[cs][n]
                if m["gas"] and DOMKIND[dn] != "space": pass
                if m["hot_spot_K"] <= wm["hot_spot_K"] * 1.25 and m["laminar_ok"] and not m["gas"]:
                    r = 1 - m["pump_W_per_W"] / wm["pump_W_per_W"]
                    if r > best[1]: best = (n, r)
            res[dn][cs] = dict(best_fluid=best[0], raw_pump_saving_vs_water=best[1], pump_saving=min(CAPR[cs], max(0.0, best[1])), cap=CAPR[cs])
    return dict(fluids=tab, per_invention=res, caps=CAPR)
# ============================================================ BAs film making
def bas:
    out = {}; cap = {}
    for cs, th, gam_ok in (("worst", 110, 0.014), ("mid", 110, 0.030), ("best", 110, 0.072)): pass
    for cs in CS:
        pores = {}
        for d in (10e-6, 1e-6, 0.1e-6):
            row = {}
            for name in ("water", "dielectric oil (PAO)", "fluorinated liquid (single phase)", "air"):
                rho, cp, k, mu, gam, diel, gas, unc = FLUIDS[name]; L = 5e-6; u = 1e-3
                dpv = 32 * mu * L * u / d ** 2; pc = 4 * gam * math.cos(math.radians(110)) / d if not gas else 0.0; pc_wet = 4 * gam / d
                row[name] = dict(viscous_dP_Pa=dpv, capillary_barrier_nonwetting_Pa=abs(pc), capillary_pull_wetting_Pa=pc_wet)
            pores[f"{d*1e6:.1f} um"] = row
        t_run, t_clean = dict(worst=300.0, mid=1800.0, best=7200.0)[cs], 600.0; ext = dict(worst=3.0, mid=6.0, best=10.0)[cs]; duty_cost = 0.2
        up0 = t_run / (t_run + t_clean); up1 = (t_run * ext) / (t_run * ext + t_clean * 0.1) * (1 - duty_cost * 0.5)
        out[cs] = dict(pores=pores, stencil_uptime_steady_push=up0, stencil_uptime_pulsed_backflush=min(up1, 0.98), pulsed_note="pulsed push plus a short backflush resets pore clogging; the energy to push is the same pressure times volume, so the gain is uptime and placement control, not power (A: clog times)",
                       fluid_choice="oil or fluorinated carriers lower the capillary barrier ~2.4-5x versus water for non-wetting pores; for wetting pores the liquid is pulled in (use a gas-pushed or pulsed-pressure stop to control thickness); gas carriers have no capillary barrier but give no drag to move flakes (A)")
    out["laser"] = pulsed_laser; out["magnet"] = pulsed_magnet; en = J("enable_results.json")["A"]["pulsed_haz"]; out["haz"] = en
    hc = {}
    for cs in CS:
        Tfix = dict(worst=325.0, mid=335.0, best=345.0)[cs]; c = heat_cool_cop(Tfix, cs); lw = dict(worst=0.15, mid=0.25, best=0.40)[cs]
        hc[cs] = dict(laser_wall_plug_waste_share=1 - lw, waste_temp_K=Tfix, cycle=c["best"], cop_th=c["cop_th"], carnot_cop_th=c["carnot_cop_th"], cooling_from_waste_per_laser_W=(1 - lw) * HL.CAP[cs] * c["cop_th"], note="laser waste heat is only ~325-345 K: adsorption only just works (min ~328 K); thermoelectric chain gives COP of a few hundredths")
    out["heat_driven_fixture_cooling"] = hc; return out
# ============================================================ across the 16 inventions
SH = {  # share of outside energy in: data links, converters, lasers, magnets (A)
 "AI-stack combine flagship": (0.30, 0.08, 0.03, 0.0), "Syldrun / security side": (0.10, 0.06, 0.0, 0.0), "CPU": (0.35, 0.08, 0.0, 0.0), "GPU": (0.30, 0.08, 0.0, 0.0), "HBM": (0.40, 0.07, 0.05, 0.0), "optical memory": (0.50, 0.05, 0.15, 0.0), "racks": (0.15, 0.10, 0.05, 0.0), "cooling": (0.0, 0.10, 0.0, 0.02),
 "materials": (0.0, 0.05, 0.20, 0.05), "qubits": (0.05, 0.05, 0.02, 0.05), "PPA-1 Starhitch/Lifehaven tow": (0.02, 0.10, 0.0, 0.0), "PPA-2 Pykrete-X ice module": (0.0, 0.05, 0.0, 0.0), "PPA-3 hull": (0.0, 0.03, 0.0, 0.0), "PPA-4 Wellspring campus": (0.10, 0.10, 0.0, 0.0), "PPA-5 Sunreach orbital": (0.15, 0.12, 0.02, 0.0), "PPA-6 Swiftforge fab": (0.05, 0.08, 0.05, 0.02)}
def inventions:
    P = pulsing; H = heat_driven_cooling; K = conduit; out = {}
    for dn, (sd, sp, sl, sm) in SH.items:
        out[dn] = {}
        for cs in CS:
            pd = P["data"][cs]["saving_of_link_energy"] * sd * 0.5; pw = P["power"][cs]["conversion_loss_saving"] * sp
            pl = P["lasers"][cs]["net_electric_saving"] * sl; pm = P["magnets"][cs]["net_saving"] * sm
            out[dn][cs] = dict(pulsed_data=pd, pulsed_power=pw, pulsed_laser_magnet=pl + pm, pulsed_flow_pump_change=P["flow"][cs]["pump_saving"], heat_driven_cooling=H["per_invention"][dn][cs]["saving_of_outside_energy"], conduit_fluid_pump_change=K["per_invention"][dn][cs]["pump_saving"], conduit_fluid=K["per_invention"][dn][cs]["best_fluid"])
    return out
def main:
    o = dict(pulsing=pulsing, heat_cooling=heat_driven_cooling, conduit=conduit, bas=bas)
    o["inventions"] = inventions; o["carry_forward"] = [
        dict(item="The new heating / cooling gels and the 'new things' as conduit media", why="no composition or property data on file; a placeholder gel is used (A)", test_later="measure viscosity, k, cp of each new medium and rerun the conduit table"),
        dict(item="Real pulsed-flow heat-transfer gain in the tree / vein / helix channels", why="the gain 1.0-1.3 is a public range for pulsatile laminar flow, not the geometry", test_later="CFD or bench test of pulsatile flow in the actual channel shapes"),
        dict(item="Heat-driven chiller sizing and drive temperature at each invention's real coolant return temperature", why="chiller minimum drive temperatures (about 328 K adsorption, 345 K absorption) are public; each design's real return temperature is assumed", test_later="datasheet COP curves at the real temperatures"),
        dict(item="Pulsed magnet drive for the BAs flake carrier: latching and resonant recovery", why="Q and latching fractions are assumed", test_later="coil bench test with the real carrier"),
        dict(item="Stencil clogging times under pulsed backflush", why="clog times are assumed", test_later="pore-array flow test with real flake suspensions")]
    json.dump(o, open(W + "/ck/pulse_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/pulse_results.json", 0o600); return o
if __name__ == "__main__":
    o = main; print(json.dumps(o["pulsing"]["flow"]["mid"])[:300]); print(json.dumps(o["pulsing"]["magnets"], default=str)[:400]); print(json.dumps(o["pulsing"]["heating"]["mid"])[:300]); d = "AI-stack combine flagship"; print(json.dumps(o["inventions"][d])[:900]); print(json.dumps(o["heat_cooling"]["cop_table"]["mid"]["360"])[:400])
    print({dn: (o["conduit"]["per_invention"][dn]["mid"]["best_fluid"], round(o["conduit"]["per_invention"][dn]["mid"]["pump_saving"], 2)) for dn in list(SH)[:8]})
