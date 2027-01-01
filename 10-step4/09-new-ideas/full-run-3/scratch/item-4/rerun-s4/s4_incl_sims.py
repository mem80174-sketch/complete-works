#!/usr/bin/env python3
"""FINAL INCLUSION PASS additions (project ): first-pass sims for the idea classes that step 4 had only partly covered or not at all: sound / vibration (#15), gravity, magnets (#23-#25 incl. magnetic-field storage and shielding), superfluids / ionization / electrolysis (#31, #32),
gunpowder / explosions (recorded, excluded for safety), dry ice and pykrete cold stores (#2 / PPA-2). Public constants (checked against standard references from memory, labelled (A) where assumed). worst / middle / best. Local numerics only."""
import os, sys, json, math
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); CS = ("worst", "mid", "best")
import s4_channels as CH
G = 9.81
def sound:
    out = {}
    for cs, phi, enh, cost in (("worst", 0.10, 1.10, 0.05), ("mid", 0.20, 1.40, 0.03), ("best", 0.30, 2.00, 0.02)):
        Tc, Th = 250.0, 300.0; cop_c = Tc / (Th - Tc); cop = phi * cop_c
        base = CH.network("straight parallel (baseline)", cs, 100.0, True); c = CH.CASE[cs]
        dT_new = (base["dT_wall"] / enh + base["dT_fluid_mean"]) * base["maldistribution"] + base["dT_foul"]
        out[cs] = dict(thermoacoustic_cop=cop, thermoacoustic_carnot_cop=cop_c, fraction_of_carnot=phi, acoustic_streaming_nu_gain=enh, hot_spot_rise_plain_K=base["dT_hot"], hot_spot_rise_with_ultrasound_K=dT_new, acoustic_power_cost_share_of_heat=cost,
                       net_note=("the rise drops by %.1f K but the acoustic drive costs %.0f%% of the heat load as electricity" % (base["dT_hot"] - dT_new, 100 * cost)), vibration_harvest_W_per_cm3=dict(worst=1e-5, mid=1e-4, best=3e-4)[cs], harvest_note="piezo harvesters give 10-300 microwatt per cm3: negligible against 100 W/cm2; vibration is a nuisance (resonance) or a pumping aid, not an energy source")
    return out
def gravity:
    out = {}
    for cs, H, D, dT, mu in (("worst", 0.5, 6e-3, 15.0, 1.0e-3), ("mid", 1.0, 10e-3, 20.0, 0.8e-3), ("best", 3.0, 10e-3, 30.0, 0.6e-3)):
        beta = 3e-4; L = 3 * H + 1.0; dP = 1000 * G * beta * dT * H; Vd = math.pi * D ** 4 * dP / (128 * mu * L); Re = 4 * 1000 * Vd / (math.pi * D * mu)
        Q = 1000 * Vd * 4180 * dT
        out[cs] = dict(height_m=H, bore_mm=D * 1e3, loop_dT=dT, driving_pressure_Pa=dP, flow_ml_s=Vd * 1e6, reynolds=Re, laminar_ok=Re < 2300, passive_heat_W=Q, loops_for_20kW_rack=20000 / Q, note="a pump-free thermosiphon moves heat by buoyancy alone: no pump energy, no moving parts (a run-on-its-own cooling path, ); capacity is small per loop so racks need many loops")
        m = 1000.0; h = 100.0; E = m * G * h; out[cs]["gravity_store_kWh_per_tonne_100m"] = E / 3.6e6; out[cs]["gravity_store_round_trip"] = dict(worst=0.75, mid=0.82, best=0.90)[cs]
    return out
def magnets:
    mu0 = 4e-7 * math.pi; out = {}
    for cs, B, dTad, phi, eta_mhd, mur in (("worst", 1.0, 2.0, 0.20, 0.01, 1e4), ("mid", 5.0, 3.0, 0.35, 0.03, 2e4), ("best", 10.0, 3.0, 0.50, 0.05, 5e4)):
        e = B ** 2 / (2 * mu0); kWh_m3 = e / 3.6e6; lfp = 300.0
        Tc, Th = 290.0, 310.0; cop_c = Tc / (Th - Tc); span = dTad * 1.5 * 4
        out[cs] = dict(field_T=B, smes_J_m3=e, smes_kWh_m3=kWh_m3, battery_kWh_m3=lfp, smes_vs_battery=kWh_m3 / lfp, cryo_cost_note="the superconducting coil needs cooling (x3 to x15 of the heat leak at 77 K to 4 K, E4 cryo factors)", magnetocaloric_dT_per_cycle=dTad * min(B, 1.5), magnetocaloric_span_K=span, magnetocaloric_cop=phi * cop_c, mhd_pump_efficiency=eta_mhd,
                       shield_factor_1mm_mumetal_R50mm=1 + mur * 1e-3 / (2 * 0.05), note="stored magnetic energy density is far below a battery (B^2/2mu0); magnetocaloric cooling is a few kelvin per tesla (Gd ~2-3 K/T) with 20-50% of Carnot at best; liquid-metal MHD pumping is a few percent efficient; mu-metal shields give ~10^2 field reduction per mm-thin shell")
    return out
def superfluid_ion:
    out = {}
    for cs, ele, fc, ion, cost in (("worst", 0.65, 0.45, 1.5, 0.02), ("mid", 0.72, 0.55, 2.2, 0.01), ("best", 0.80, 0.60, 3.0, 0.005)):
        dG, dH = 237.1, 285.8; ts = (dH - dG) / dH
        out[cs] = dict(electrolyser_eff=ele, fuel_cell_eff=fc, hydrogen_round_trip=ele * fc, heat_share_of_enthalpy_needed_at_thermoneutral=ts, hydrogen_note="electrolysis / ionisation as a store for diverted energy: round trip under ~50%; part of the splitting energy (17%) can be supplied as heat (the 'excess heat to other forms')",
                       he_II_effective_k_W_mK=dict(worst=1e4, mid=5e4, best=1e5)[cs], he_II_note="superfluid helium transports heat with effective conductivity of order 10^4-10^5 W/m/K but only near 2 K: relevant to cryogenic qubit stages, not to room-temperature chips (A)", ion_wind_nu_gain=ion, ion_wind_power_cost_share=cost, ion_note="electro-hydrodynamic (ion-wind) enhancement of convection, public range x1.5-3 for natural convection, costs ~0.5-2% of the heat as electricity (A)")
    return out
def explosives_cold:
    return dict(black_powder_MJ_kg=3.0, tnt_MJ_kg=4.2, li_ion_MJ_kg=0.9, status="gunpowder / explosions (#class gunpowder-explosions): ENERGY NUMBERS ONLY; excluded from the design set for safety (flagged in MAG-4); no sim of use", dry_ice_kJ_kg=571.0, ice_kJ_kg=334.0, pykrete_14pct_sawdust_kJ_kg=334.0 * 0.86, dry_ice_kWh_per_kg=571.0 / 3600, note="cold stores for PPA-2: dry ice stores 1.7x the cold per kg of water ice at 195 K (colder, so it also costs more to make: carnot factor); pykrete with 14% sawdust keeps 86% of ice per kg and gains strength")
if __name__ == "__main__":
    out = dict(sound=sound, gravity=gravity, magnets=magnets, superfluid_ion=superfluid_ion, explosives_cold=explosives_cold)
    json.dump(out, open(W + "/ck/incl_sims.json", "w"), indent=1, default=str); os.chmod(W + "/ck/incl_sims.json", 0o600); print("done")
