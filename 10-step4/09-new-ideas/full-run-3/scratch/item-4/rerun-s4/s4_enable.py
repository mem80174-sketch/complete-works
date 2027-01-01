#!/usr/bin/env python3
"""STEP 4 add-on (project : " inventions").
the prism / optical work (INVENTIONS-MASTER #7 prism optical memory, #8 TwinPath 0/1 light split, #9 light bits, #10 pulsed laser, #12 tray lasers, #19 angle tuning, #38 colour-light matcher, N2 prism-face spacer, N3 coolant+light core)
and the materials (#13 copper/base, #14 ceramics, #16 vacuum, #17 radiator, #22 space-foil covers, #28-30 natural / new media TS-M01–TS-M10 incl. TS-M04 MR-fluid, TS-M08 fusible-alloy paste, #35 diamond replacements, AlN film, Cu-diamond, aerographite, aerogel, [REDACTED media A])
applied as ENABLERS to: (A) the BAs film routes, (B) AC/DC, pendulum, boost / slow-down concepts, (C) every one of the 16 flow-model inventions. worst / mid / best. Physics where public; assumptions marked (A).
Honest rule: where an enabler does NOT help (or costs energy) the result says so."""
import os, sys, json, math, itertools
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_bas as BS
CS = ("worst", "mid", "best"); out = {}
SIG = 5.670374e-8
# ---------------------------------------------------------------- A. BAs film routes
def a_prism_laser:
    res = {}
    for cs, N, loss, dtheta in (("worst", 4, 0.04, 10e-6), ("mid", 16, 0.01, 3e-6), ("best", 64, 0.003, 1e-6)):
        stages = math.ceil(math.log2(N)); surfaces = 2 * stages; eff = (1 - loss) ** surfaces        # each split stage = 2 surfaces
        base_h = {"worst": 2.53, "mid": 0.25, "best": 0.025}[cs]                                       # thinning hours / cm2 100->1 um at the 1e6-1e7 Hz rate of s4_bas (single beam)
        h = base_h / (N * eff); L = 0.1; pos_um = L * dtheta * 1e6; spot = 10.0
        # shared heat: N beams each at 1/N of the pulse energy -> same removal rate density; heat per area unchanged but peak spot heat is split
        res[cs] = dict(beams=N, split_stages=stages, optical_efficiency=eff, hours_per_cm2_single=base_h, hours_per_cm2_split=h, speedup=base_h / h, beam_position_error_um=pos_um, error_over_spot=pos_um / spot,
                       seam_alignment_ok_for_100um_tiles=pos_um < 5.0, note="prisms / splitters steer one laser to N spots at once (the #7 prism with angles, #8 split light, #19 angle tuning); position error = path length x angle error")
    return res
def a_twinpath_patterns:
    res = {}
    for cs, K, s in (("worst", 20, 0.6), ("mid", 50, 1.0), ("best", 200, 1.4)):
        w = [1 / (r ** s) for r in range(1, K + 1)]; tot = sum(w); p = [x / tot for x in w]
        cost = lambda order: sum(p[i] * (order.index(i) + 1) for i in range(K))                          # cost = position in the selection chain (short path for common patterns)
        rnd = (K + 1) / 2; freq = sum(p[i] * (i + 1) for i in range(K))
        res[cs] = dict(patterns=K, zipf_exponent=s, mean_switch_steps_unordered=rnd, mean_switch_steps_twinpath=freq, saving=1 - freq / rnd, note="the #8: the pattern used most often gets the shortest optical / switching path; repeating tile and pore patterns are heavily skewed (A: Zipf)")
    return res
def a_pulsed_haz:
    res = {}
    for cs, haz_cw, haz_p in (("worst", 30.0, 1.5), ("mid", 20.0, 0.6), ("best", 10.0, 0.2)):                  # heat-affected depth um, continuous vs pulsed ultrafast (A)
        ratio = haz_p / haz_cw; res[cs] = dict(haz_cw_um=haz_cw, haz_pulsed_um=haz_p, arsenic_released_vs_cw=ratio, damaged_layer_vs_100nm_target=haz_p / 0.1, note="the #10 pulsed / change-only laser keeps the heat-affected zone and the arsenic released small")
    return res
def a_light_recycle:
    res = {}
    for cs, a, Rm, nb in (("worst", 0.15, 0.90, 2), ("mid", 0.25, 0.97, 4), ("best", 0.40, 0.995, 8)):
        # unabsorbed light retro-reflected back onto the film nb times with mirror reflectivity Rm (cavity / prism return, pendulum-style energy exchange)
        used = 0.0; left = 1.0
        for i in range(nb + 1):
            used += left * a; left = left * (1 - a) * (Rm if i < nb else 1.0)
        res[cs] = dict(absorbed_single_pass=a, absorbed_with_recycling=used, wall_plug_energy_saving=1 - a / used, note="prism / mirror return of the reflected beam: public optical-cavity idea; the prism work supplies the angles")
    return res
def a_radiative_vacuum:
    res = {}
    for cs, eps, Tp, q in (("worst", 0.3, 400.0, 50e4), ("mid", 0.6, 350.0, 50e4), ("best", 0.9, 330.0, 50e4)):
        qrad = eps * SIG * (Tp ** 4 - 77.0 ** 4) * 1.0                                                 # to a cold shield at 77 K, W/m2
        qrad300 = eps * SIG * (Tp ** 4 - 300.0 ** 4)
        res[cs] = dict(emissivity=eps, part_temp_K=Tp, radiated_W_cm2_to_77K=qrad / 1e4, radiated_W_cm2_to_300K=qrad300 / 1e4, absorbed_avg_W_cm2=q / 1e4, radiative_share_of_laser_heat=min(1.0, qrad / q),
                       note="in a vacuum process chamber radiation alone removes ~0.1-1 W/cm2, a small part of the heat from laser thinning (50 W/cm2 absorbed average): conduction through the cooling stack must do the work; vacuum (#16) is for arsenic containment and clean surfaces, not for cooling")
    return res
def a_stencil_ceramics:
    res = {}
    H_BAS = 19.0
    for cs, Wscale in (("worst", 3.0), ("mid", 1.0), ("best", 0.3)):
        rows = []
        for nm, H in (("AlN ceramic (the ceramics #14)", 11.0), ("Si3N4 ceramic", 15.0), ("SiC ceramic", 25.0), ("alumina", 15.0), ("diamond-coated (the #35 diamond replacement set)", 80.0), ("cBN", 45.0)):
            wear_nm_per_fill = (Wscale * 0.02 * (H_BAS / H) ** 3) if H_BAS > H else Wscale * 0.001          # abrasive wear of pore wall per powder fill (A), nm
            fills = (0.1 * 300.0) / wear_nm_per_fill                                                        # pore widens 10% of 300 nm
            rows.append(dict(material=nm, hardness_GPa=H, wear_nm_per_fill=wear_nm_per_fill, fills_until_pore_10pct_wider=fills))
        res[cs] = rows
    return res
def a_mr_carrier:
    res = {}
    for cs in CS:
        m = BS.MAGC[cs]; out6 = BS.route6(cs)["residue"]; th_f = m["theta"] * 0.1                                 # carrier liquid (the TS-M04 MR-fluid / ferrofluid style) not bonded: residue coverage x0.1 (A)
        c_fe = 2 * th_f * 1e19 / (7.3e28 * 0.5e-6); kfac = 1.0 / (1.0 + m["S"] * c_fe * 1e3); cc = BS.CASE[cs]
        res[cs] = dict(residue_coverage_bonded=m["theta"], residue_coverage_fluid=th_f, k_film_clean=BS.k_of_t(cc, 0.5), k_film_bonded_residue=out6["k_film_residue"], k_film_fluid_residue=BS.k_of_t(cc, 0.5) * kfac,
                       note="the TS-M04 MR-fluid (magnetic particles in a carrier liquid) is exactly a ready-made magnetic carrier for the  idea; rinsing a liquid carrier leaves less than a bonded coating (A: 10x less)")
    return res
def a_cooling_fixture:
    res = {}
    for cs, Rdry, Rgal, Rcudia in (("worst", 3e-4, 4e-5, 1.0), ("mid", 2e-4, 2e-5, 0.9), ("best", 1e-4, 1e-5, 0.8)):                      # contact R holding the film (dry vs [REDACTED media A] paste), m2K/W (A)
        q = 5e5; res[cs] = dict(dT_dry_contact_K=q * (Rdry + BS.R_REST[cs]), dT_his_[REDACTED media A]_paste_K=q * (Rgal + BS.R_REST[cs]), dT_with_cu_diamond_spreader_K=q * (Rgal + BS.R_REST[cs] * Rcudia), note="the pastes ([REDACTED media A], TS-M01 aligned BN/graphite) and Cu-diamond spreader (#13, #30) as the fixture that holds the film during thinning; [REDACTED media A] on a semiconductor line is a contamination risk (flag)")
    return res
# ---------------------------------------------------------------- B. AC/DC, pendulum, boost / slow-down
def b_power_by_light:
    res = {}
    for cs, laser, opt, pv in (("worst", 0.35, 0.90, 0.35), ("mid", 0.45, 0.95, 0.45), ("best", 0.60, 0.98, 0.55)):
        ch = laser * opt * pv; acdc = {"worst": 0.86, "mid": 0.90, "best": 0.94}[cs]
        res[cs] = dict(light_chain_efficiency=ch, acdc_dc_chain_efficiency=acdc, extra_energy_cost_factor=acdc / ch, note="the #12 tray lasers as POWER delivery (laser, prism / fibre, photovoltaic receiver) is worse than a wire on energy; its value is isolation (no electrical path, no common-mode noise, an air-gap for power) which supports the separate-resource / DMZ designs, and its cost must be counted against the energy cut")
    return res
def b_optical_data_energy:
    res = {}
    for cs, r in (("worst", 0.9), ("mid", 0.5), ("best", 0.2)):
        res[cs] = dict(optical_over_electrical_energy_per_bit=r, saving_of_data_movement_energy=1 - r, note="the #7/#9 light bits and #10 pulsed laser: energy per bit moved including laser wall-plug at the average duty (A); also a speed-up with no added energy (no RC delay) = a  zero-added-input boost")
    return res
def b_ripple_ceramics:
    res = {}
    E_kW = 1.5915494309189533                                                                            # J per kW to buffer, single-phase 50 Hz (s4_flow E2)
    for cs, dens in (("worst", 0.5), ("mid", 1.5), ("best", 3.0)):                                         # J/cm3 usable, electrolytic ~0.5, ceramic (the #14) 1.5-3 (A)
        res[cs] = dict(buffer_energy_J_per_kW=E_kW, energy_density_J_cm3=dens, buffer_volume_cm3_per_kW=E_kW / dens, note="the ceramics (#14) as the ripple-buffer dielectric; three-phase or DC (E2) removes the buffer entirely, which beats any dielectric")
    return res
def b_pendulum_optical:
    res = {}
    for cs, Q in (("worst", 1e3), ("mid", 1e5), ("best", 1e7)):
        loss = 1 - math.exp(-2 * math.pi / Q); res[cs] = dict(Q=Q, loss_per_cycle=loss, cycles_to_half=math.log(2) / (2 * math.pi / Q), note="a prism / mirror cavity is an optical pendulum: light swings between mirrors with Q set by mirror loss (same loss-per-cycle law as the mechanical pendulum in E1)")
    return res
def b_heat_store_insulation:
    res = {}
    for cs, k_ins, t_ins in (("worst", 0.04, 0.02), ("mid", 0.02, 0.03), ("best", 0.004, 0.03)):               # still air / aerogel / vacuum-panel class conductivity (the aerogel, aerographite, vacuum #16 / #22), W/m/K
        A = 1.0; C = 4.2e6 * 0.1 * A; U = k_ins / t_ins; tau = C / U                                          # a 100 mm thick water-like store, 1 m2, J/K, tau seconds
        res[cs] = dict(k_insulation=k_ins, time_constant_h=tau / 3600, heat_kept_after_1h=math.exp(-3600 / tau), heat_kept_after_12h=math.exp(-12 * 3600 / tau), note="the aerogel / aerographite / vacuum covers keep recovered heat long enough to reuse it later (slow-down capture of heat); a store that is not insulated loses it")
    return res
def b_twinpath_boost:
    return dict(note="the #8 TwinPath short path for common bits is a zero-added-input speed-up (frequency-ordered paths): measured in s4_reverse R1 as 25-60% time saved on the check chain (see section 5); optical splits make the same ordering physical")
# ---------------------------------------------------------------- C. all 16 inventions (post-processing of the flow model, (A) weights)
WTS = {"AI-stack combine flagship": (0.30, 0.02, 0.05), "Syldrun / security side": (0.35, 0.0, 0.0), "CPU": (0.25, 0.02, 0.03), "GPU": (0.30, 0.02, 0.03), "HBM": (0.55, 0.02, 0.02), "optical memory": (0.70, 0.01, 0.0),
       "racks": (0.25, 0.05, 0.10), "cooling": (0.05, 0.10, 0.30), "materials": (0.0, 0.15, 0.20), "qubits": (0.15, 0.40, 0.05), "PPA-1 Starhitch/Lifehaven tow": (0.02, 0.08, 0.05), "PPA-2 Pykrete-X ice module": (0.0, 0.35, 0.10),
       "PPA-3 hull": (0.0, 0.20, 0.05), "PPA-4 Wellspring campus": (0.15, 0.05, 0.20), "PPA-5 Sunreach orbital": (0.15, 0.25, 0.10), "PPA-6 Swiftforge fab": (0.05, 0.10, 0.05)}
def c_all:
    fl = json.load(open(W + "/ck/flow_results.json"))["E5_net_balance"]; opt = {"worst": 0.10, "mid": 0.50, "best": 0.80}; rad = {"worst": 0.30, "mid": 0.60, "best": 0.90}; ret = {"worst": 0.10, "mid": 0.30, "best": 0.60}
    res = {}
    for dn, (ds, ls, ss) in WTS.items:
        res[dn] = {}
        for cs in CS:
            cut0 = fl[dn][cs]["cut_in_outside_energy"]; s_opt = ds * opt[cs]; s_rad = ls * rad[cs]; s_st = ss * ret[cs]
            # enablers act on the remaining outside energy, in sequence (no double counting)
            rem = (1 - cut0); rem_o = rem * (1 - s_opt); rem_r = rem_o * (1 - s_rad); rem_s = rem_r * (1 - s_st)
            res[dn][cs] = dict(cut_flow_only=cut0, saving_optical_data=s_opt, saving_radiative_control=s_rad, saving_heat_store=s_st, cut_with_enablers=1 - rem_s,
                               added_by_optical=cut0 and (1 - rem_o) - cut0, added_by_radiative=(1 - rem_r) - (1 - rem_o), added_by_store=(1 - rem_s) - (1 - rem_r), self_run_flow=fl[dn][cs]["self_run_fraction"])
    return res
if __name__ == "__main__":
    out = dict(A=dict(prism_laser=a_prism_laser, twinpath_patterns=a_twinpath_patterns, pulsed_haz=a_pulsed_haz, light_recycle=a_light_recycle, radiative_vacuum=a_radiative_vacuum, stencil_ceramics=a_stencil_ceramics, mr_carrier=a_mr_carrier, cooling_fixture=a_cooling_fixture),
               B=dict(power_by_light=b_power_by_light, optical_data_energy=b_optical_data_energy, ripple_ceramics=b_ripple_ceramics, pendulum_optical=b_pendulum_optical, heat_store_insulation=b_heat_store_insulation, twinpath_boost=b_twinpath_boost),
               C=c_all, weights=WTS, carry_forward=[
        dict(item="N2 prism-face spacer and N3 coolant + light hollow core", why="no geometry or optical-loss data in the record; only the idea is on file", test_later="optical path loss and thermal resistance of a light-carrying coolant channel"),
        dict(item="The prism angles for the pulsed laser patterning (real prism geometry and wavelength)", why="the record gives no wavelength, pulse energy or prism angles", test_later="ray-trace of the splitter chain and the real beam-position budget"),
        dict(item="Enablers as search knobs in the combine loop", why="combine rounds 9-11 were already running; adding knobs would restart them (told: do not start over)", test_later="add optical-data and radiative-control knobs to the next combine round and re-run to plateau"),
        dict(item="Colour-light matcher / translator (#38) as a process-recipe lock in the film line", why="no line to attach it to", test_later="with the real line (hardware-in-the-loop)"),
        dict(item="Real optical-link energy per bit and laser duty for the stack", why="the data-movement share and optical efficiency are assumptions (A)", test_later="replace with measured or datasheet numbers")])
    json.dump(out, open(W + "/ck/enable_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/enable_results.json", 0o600); print("done")
