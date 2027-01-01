#!/usr/bin/env python3
"""- (project, Nov 20 2026 1:31-) for the BAs film / crystal growth and for the cooling / data / power paths:
  vessels it sits in (tub / hole in the ground / beakers, funnels, distillery shapes; covered or partly covered; vacuum or not) with shapes that make the gas always collect and leave at ONE spot so re-bonding is easier;
  centrifugal force;  the REVERSE (centripetal: vortex / whirlpool inflow, cyclone-style inward collection, counter-rotation);  multi-chambers of the designs;  generic PUBLIC designs (multi-zone CVD furnace, sealed ampoule, cluster tool, cascade reactor) as baselines and combos (marked PUBLIC, not the claim);
  webs (spiderweb radial / spiral, mesh, lattice);  canals and locks (staged gated transfer of solution level, gas, pressure and temperature).
Earliest earlier words in the master log: spinning devices #0733 (17 Nov 1:25 AM), spin / magnets #0738, spinning #0742; vessel shapes, webs, canals / locks, multi-chamber: nothing earlier (first in  /  /  / ); the 'lock key clock' (#0892) is a different concept.
Public physics (view factors, Stokes drift, Taylor-Couette, Gibson-Ashby lattices, canal side ponds), (A) assumed values; worst / middle / best. Local numerics only."""
import os, sys, json, math, itertools
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); CS = ("worst", "mid", "best"); G = 9.81
import s4_growth as GR, s4_bas as BA
J = lambda n: json.load(open(W + "/ck/" + n))
# ============================================================ V1 vessels ()
def f_disc(r, h):
    R = r / h; X = 2 + 1 / R ** 2; return 0.5 * (X - math.sqrt(X * X - 4))
def vessels:
    out = {}
    for cs, A, copen, wr, etaf, stick, ret in (("worst", 0.5, 0.10, 0.5, 0.60, 0.90, 0.50), ("mid", 1.5, 0.03, 0.7, 0.85, 0.97, 0.80), ("best", 5.0, 0.005, 0.9, 0.97, 0.99, 0.95)):
        F = f_disc(1.0, A); open_lost = F + (1 - F) * (1 - wr)
        d = {}
        d["open tray, no cover (vacuum or not)"] = dict(loss_fraction=1.0 if A < 0.3 else open_lost * 0 + 1.0, note="baseline: every vapour molecule that leaves the surface is pumped away")
        d["deep open tub / hole in the ground, walls cold and sloping back (vacuum or not)"] = dict(loss_fraction=open_lost, view_factor_to_opening=F, aspect_depth_over_radius=A, note="deep walls hide the surface from the opening; arsenic that hits cold walls drains back")
        d["tub with a flat lid (seams)"] = dict(loss_fraction=copen + (1 - copen) * (1 - wr), note="a cover keeps most of it; vapour that hits cold walls drains back; seams leak")
        d["partial cover (half)"] = dict(loss_fraction=0.5 * open_lost + 0.5 * (copen + (1 - copen) * (1 - wr)), note="half covered")
        fun_lost = (1 - etaf) * (1 - wr) + etaf * (1 - stick * ret) * 0 + etaf * (1 - ret)
        d["funnel lid to one outlet with condenser and reflux (distillery head)"] = dict(loss_fraction=copen * 0.3 + (1 - copen * 0.3) * ((1 - etaf) * (1 - wr) + etaf * (1 - stick * ret)), captured_at_one_spot=etaf, directly_reinjectable_share=etaf * stick * ret, condenser_sticking=stick, returned_to_bath=ret, note="the cone sends the vapour to a single cold outlet; there it condenses and is returned as dosing (re-bonding in the bath, )")
        out[cs] = d
    return out
# ============================================================ V2 centrifugal / centripetal (, )
SOLV = {"water": (997.0, 1.0e-3), "bismuth flux (liquid metal)": (9800.0, 1.5e-3), "tin flux": (6900.0, 1.2e-3), "glycol": (1110.0, 1.6e-2)}
def drift(drho, a, r_p, mu): return (2.0 / 9.0) * drho * a * r_p ** 2 / mu
def spin:
    out = {}
    for cs, rpm, r_v, Gam, Q, h, pw in (("worst", 60, 0.15, 1e-3, 1.0 / 6e4, 0.05, 2.0), ("mid", 300, 0.15, 1e-2, 3.0 / 6e4, 0.05, 1.0), ("best", 1000, 0.15, 5e-2, 10.0 / 6e4, 0.05, 0.5)):
        w = rpm * 2 * math.pi / 60; ac = w * w * r_v; res = {}
        for sn, (rho, mu) in SOLV.items:
            b = drift(rho - 1.2, ac, 50e-6, mu); bg = drift(rho - 1.2, G, 50e-6, mu); stokes = rho * b * 100e-6 / mu < 1.0
            if not stokes: b = min(b, 0.25 * math.sqrt(ac / G)); bg = min(bg, 0.25)                         # Stokes fails above Re 1: use a bubble-rise speed that scales as sqrt(g) (A)
            p_ = drift(5220.0 - rho, ac, 0.5e-6, mu); pg = drift(5220.0 - rho, G, 0.5e-6, mu)
            res[sn] = dict(stokes_valid=stokes, centrifugal_accel_g=ac / G, bubble_50um_inward_mm_s=b * 1e3, bubble_vs_gravity_x=b / bg, BAs_1um_particle_mm_s=p_ * 1e3, BAs_particle_direction="outward (heavier than solvent)" if p_ > 0 else "inward (lighter than solvent)", collect_bubble_0p1m_s=0.1 / max(abs(b), 1e-12), reynolds_bubble_at_this_speed=rho * abs(b) * 100e-6 / mu)
        # centripetal inflow vortex (): free vortex v_theta = Gamma / (2 pi r), radial inflow Q / (2 pi r h); heavy particle balance r_eq
        rho, mu = SOLV["water"]; rp = 0.5e-6; dr = 5220.0 - rho
        f = lambda r: Q / (2 * math.pi * r * h) - drift(dr, (Gam / (2 * math.pi * r)) ** 2 / r, rp, mu)
        lo, hi = 1e-3, 1.0; r_eq = None
        if f(hi) > 0 and f(lo) < 0:
            for _ in range(100):
                m = math.sqrt(lo * hi)
                if f(m) < 0: lo = m
                else: hi = m
            r_eq = m
        u_in = {f"{r*100:.0f} cm": Q / (2 * math.pi * r * h) * 1e3 for r in (0.01, 0.05, 0.10)}
        bub_in = {f"{r*100:.0f} cm": drift(rho - 1.2, (Gam / (2 * math.pi * r)) ** 2 / r, 50e-6, mu) * 1e3 for r in (0.01, 0.05, 0.10)}
        # counter-rotating cylinders (Taylor-Couette), alternating / pulsed spin with regeneration
        enh = dict(worst=1.5, mid=2.2, best=3.0)[cs]; Ispin = 0.5 * 5.0 * r_v ** 2; E1 = 0.5 * Ispin * w * w; eta_reg = dict(worst=0.6, mid=0.8, best=0.92)[cs]; per_h = 60
        out[cs] = dict(rpm=rpm, centrifugal_accel_g=ac / G, by_solvent=res, vortex=dict(circulation_m2_s=Gam, inflow_L_min=Q * 6e4, inflow_mm_s=u_in, bubble_inward_drift_mm_s=bub_in, heavy_particle_equilibrium_radius_cm=(r_eq * 100 if r_eq else None), note="a bathtub-style inflow vortex pulls the vapour bubbles and fine solute inward; heavy particles are thrown outward again beyond the equilibrium radius (if any); a pure sink vortex has a weak centrifugal field, so forced rotation does the real separating"),
                       counter_rotation=dict(mass_transfer_gain=enh, power_share_of_process=pw / 100, note="counter-rotating cylinders make Taylor-type vortices that thin the boundary layer (public: 1.5-3x mass transfer); the drive power grows roughly as the cube of the speed"),
                       pulsed_spin=dict(energy_per_spinup_J=E1, regeneration=eta_reg, net_J_per_cycle=E1 * (1 - eta_reg), cycles_per_hour=per_h, mean_W=E1 * (1 - eta_reg) * per_h / 3600, note="alternating or pulsed spin with regenerative braking (the slow-down recovery idea): a few tenths of a watt, negligible beside the furnace"))
    return out
# ============================================================ V3 canals and locks (), multi-chambers ()
def stage_law(L0, c):
    n = max(1, round(math.sqrt(L0 / c))); return dict(N_opt=n, loss_N1=L0 + c, loss_opt=L0 / n + c * n, saving_vs_one_stage=1 - (L0 / n + c * n) / (L0 + c))
def canals:
    out = {}; fh = GR.furnace_heat
    for cs, dTc, eps, ponds, eta_p, M, Nhot in (("worst", 150.0, 0.02, 1, 0.7, 20.0, 2), ("mid", 300.0, 0.005, 2, 0.85, 20.0, 2), ("best", 600.0, 0.001, 3, 0.95, 20.0, 2)):
        thermal = {}
        for N in (1, 2, 3, 4, 6, 8):
            dT = 950.0 / N; thermal[N] = dict(step_K=dT, crack_probability=1 - math.exp(-(dT / dTc) ** 3), arsenic_leak_fraction=min(1.0, N * eps), good_after_transfer=(1 - (1 - math.exp(-(dT / dTc) ** 3))) * (1 - min(1.0, N * eps)))
        bestN = max(thermal, key=lambda n: thermal[n]["good_after_transfer"])
        Ecyc = M * 800.0 * 950.0; Phold = fh[cs]["loss_with_shields_W_m2"] * 0.5; Est = Nhot * Phold * 3600.0
        Vl = 5e-3; E_lock = 3 * 101325.0 * Vl * math.log(1e5)
        k = ponds; saved = k / (k + 1) * eta_p; dh = 0.5; V = 0.05; Epot = 1000 * G * dh * V
        out[cs] = dict(staged_transfer=thermal, best_N=bestN, energy=dict(cycle_the_furnace_MJ=Ecyc / 1e6, stage_hot_chambers_MJ_per_hour=Est / 1e6, saving=1 - Est / Ecyc, note="holding chambers hot saves energy only when they are well insulated (vacuum plus foil): in the worst case the leaks cost more than cycling the furnace"),
                       lock_cycle=dict(pump_energy_kJ_per_cycle=E_lock / 1e3, lock_volume_L=Vl * 1e3, note="a vacuum / gas lock between chambers costs a few kilojoules per transfer (3x ideal pump-down), small beside the furnace"),
                       solution_canal=dict(potential_energy_J_to_lift=Epot, side_ponds=ponds, share_recovered=saved, net_J=Epot * (1 - saved), note="canal and lock transfer of the solution by level difference: downhill is free, uphill costs rho g h V; side ponds recover a share (ideal k/(k+1), derated); trivial beside heating energy: its value is gentle, gas-tight, level-controlled transfer"))
    return out
def staged_paths:
    """the cooling / data / power paths: N gated steps instead of one big step (staged ladder): loss ~ L0/N + c N"""
    P = {"cooling (stepped coolant temperature / cascaded heat exchangers: entropy generation ~ dT^2 / N)": dict(worst=(0.20, 0.05), mid=(0.20, 0.02), best=(0.20, 0.005)), "power (multi-level converter: switching loss ~ dV^2 / N)": dict(worst=(0.10, 0.02), mid=(0.10, 0.008), best=(0.10, 0.002)), "data (staged buffer levels / lock-style gated FIFOs)": dict(worst=(0.15, 0.04), mid=(0.15, 0.015), best=(0.15, 0.004))}
    return {k: {cs: stage_law(*v[cs]) for cs in CS} for k, v in P.items}
# ============================================================ V4 webs ()
def webs:
    out = {}
    for cs, D0, phi, n, rho_rel in (("worst", 5.0, 0.25, 8, 0.05), ("mid", 1.0, 0.5, 16, 0.10), ("best", 0.2, 0.75, 32, 0.20)):
        c = BA.CASE[cs]; t = 2.0; k_solid = BA.k_of_t(c, t); k_web = BA.k_of_t(c, t / phi)
        Y_solid = math.exp(-D0 * 1.0); Y_web = math.exp(-D0 * phi)
        maldist_straight = {"worst": 0.30, "mid": 0.15, "best": 0.05}[cs]; Lspiral = {"worst": 2.5, "mid": 1.8, "best": 1.3}[cs]
        out[cs] = dict(film=dict(spokes=n, coverage=phi, k_solid_W_mK=k_solid, k_spoke_same_mass_W_mK=k_web, conductance_same_mass_vs_solid=k_web / k_solid, good_area_yield_solid=Y_solid, good_area_yield_web=Y_web, material_used=phi, note="a web film puts the same BAs mass into thicker spokes (less thickness suppression, so higher k) over a smaller area (fewer defects per site); heat has to be led along spokes to the rim or hub"),
                       channels=dict(spokes=n, flow_uniformity_gain=maldist_straight, hotspot_rise_ratio_vs_straight_manifold=1 / (1 + maldist_straight), spiral_path_length_factor=Lspiral, pump_power_ratio_spiral=Lspiral, note="equal-length radial spokes feed every spoke alike (no maldistribution); a spiral lengthens the path (pump power ~ length in laminar flow) but adds surface"),
                       scaffold=dict(relative_density=rho_rel, E_rel_stretching_dominated=rho_rel / 3, E_rel_bending_dominated=rho_rel ** 2, k_rel_in_plane=rho_rel / 3, note="a radial-plus-spiral web is bending-dominated unless it is held in tension (spider silk) or braced with diagonals: its stiffness is about rho^2 instead of rho/3 (Gibson-Ashby); fine as a growth template under tension"),
                       gas_paths=dict(collection_efficiency=dict(worst=0.5, mid=0.75, best=0.9)[cs], note="radial gutters converging on the hub outlet give every point a short path to the single collection spot (the distillery-head idea of )"),
                       chamber_layout=dict(note="hub-and-spoke chambers around a central transfer stage is the public cluster-tool layout; a web adds ring links for lateral transfer"))
    return out
# ============================================================ V5 generic PUBLIC designs vs the, architecture factors on the best growth recipe
ARCH = {  # name: (public?, loss, energy, throughput, inventory, hazard, size_limit_note) per case worst/mid/best
 "open furnace, vacuum (baseline)": (True, (1.0, 1.0, 1.0), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0), "plain"),
 "sealed ampoule (PUBLIC)": (True, (0.004, 0.001, 0.0002), (1.4, 1.2, 1.1), (0.10, 0.20, 0.40), (0.4, 0.3, 0.2), (0.7, 0.5, 0.4), "batch, crystals not films; break risk"),
 "multi-zone CVD tube furnace with arsenic source zone (PUBLIC)": (True, (0.03, 0.008, 0.002), (1.4, 1.3, 1.2), (1.0, 1.0, 1.0), (3.0, 2.5, 2.0), (2.0, 1.8, 1.5), "continuous flow, exhaust scrubbing"),
 "cluster tool: load-locked chambers on a central robot (PUBLIC)": (True, (0.02, 0.01, 0.004), (1.6, 1.5, 1.4), (2.0, 2.5, 3.0), (1.6, 1.4, 1.2), (1.3, 1.2, 1.1), "vacuum kept between steps"),
 "cascade reactor with recycle (PUBLIC)": (True, (0.05, 0.02, 0.008), (1.4, 1.3, 1.2), (2.0, 3.0, 4.0), (2.0, 1.6, 1.3), (1.6, 1.4, 1.2), "stages in series, recycle of the unreacted"),
 "the multi-chamber with canals and locks (staged gradients, liquid canals)": (False, None, None, None, None, None, " / "),
 "the multi-chamber + locks + funnel lid + web layout + spin (all the)": (False, None, None, None, None, None, "- combined")}
def arch_factors(cs, name):
    i = CS.index(cs); p, lo, en, th, inv, haz, note = ARCH[name]
    if p is not None and lo is not None: return lo[i], en[i], th[i], inv[i], haz[i]
    cn = canals[cs]; ves = vessels[cs]; sp = spin[cs]; wb = webs[cs]; bestN = cn["best_N"]; good_t = cn["staged_transfer"][bestN]["good_after_transfer"]
    liq = dict(worst=0.7, mid=0.25, best=0.05)[cs]; base_loss = 0.01 * liq * 3.0                                       # the dosing in each gated stage (floor 0.01) under a liquid cover; x3 for the transfers between stages (A)
    energy = 1.5 * (1 - 0.5 * max(0.0, cn["energy"]["saving"])) * (1 + 0.01 * sp["counter_rotation"]["power_share_of_process"] * 100 / 100)
    thr = {"worst": 2.0, "mid": 3.0, "best": 4.0}[cs]; inventory = 1.5; hazard = 1.2
    if "funnel" in name:
        fl = ves["funnel lid to one outlet with condenser and reflux (distillery head)"]["loss_fraction"]; base_loss *= fl; inventory *= 1.2
        base_loss *= 1.0 / sp["counter_rotation"]["mass_transfer_gain"] ** 0 ; thr *= 1.0 + 0.2 * (sp["counter_rotation"]["mass_transfer_gain"] - 1) / 2
        energy *= 1.0 + 0.02
        base_loss *= 1.0 - 0.3 * wb["gas_paths"]["collection_efficiency"]
    return max(base_loss, 0.002), energy / good_t ** 0 * (1 / 1.0), thr * good_t, inventory, hazard
def architectures:
    out = {}; rec = GR.search
    for cs in CS:
        b = rec[cs]["best_thermal_result"]; base_loss_base = GR.loss_nm_s(1250.0, dict(worst=1.0, mid=0.3, best=0.1)[cs]); rows = {}
        rt = GR.recapture[cs]; t_run = rt["run_time_h"] * 3600; d = 1000.0
        for name in ARCH:
            lo, en, th, inv, hz = arch_factors(cs, name); lost = base_loss_base * lo * t_run; good = max(0.0, 1 - lost / d) * (0.9 if "ampoule" in name else 1.0)
            # the staged designs also pay the thermal-shock risk at transfer
            if name.startswith("the"):
                cn = canals[cs]; good *= cn["staged_transfer"][cn["best_N"]]["good_after_transfer"]
            haz_inv = inv * hz; score = good * th / (en * math.sqrt(haz_inv))
            rows[name] = dict(public=ARCH[name][0], loss_factor=lo, energy_factor=en, throughput_x=th, inventory_x=inv, hazard_x=hz, good_film=good, score=score, note=ARCH[name][6])
        best_pub = max((n for n in rows if rows[n]["public"]), key=lambda n: rows[n]["score"]); best_his = max((n for n in rows if not rows[n]["public"]), key=lambda n: rows[n]["score"])
        out[cs] = dict(rows=rows, best_public=best_pub, best_his=best_his, his_over_public=rows[best_his]["score"] / max(rows[best_pub]["score"], 1e-9), winner=("the" if rows[best_his]["score"] > rows[best_pub]["score"] else "public"))
    return out
def main:
    o = dict(vessels=vessels, spin=spin, canals=canals, staged_paths=staged_paths, webs=webs, architectures=architectures)
    o["carry_forward"] = [dict(item="Real geometry and sticking of As on the vessel walls, lid and condenser", why="view factors are ideal; sticking and return fractions are assumed", test_later="Monte-Carlo free-molecular transport on the real vessel CAD, then a surrogate-gas test"),
                          dict(item="Spin rate, vessel size and solvent density in the designs", why="values chosen as a range (60-1000 rpm, 0.15 m)", test_later="bench centrifuge test with a surrogate solute and gas bubbles"),
                          dict(item="Lock timing, leak per lock and thermal shock limit of BAs on the chambers", why="leak 0.1-2% per lock and shock step 150-600 K are assumptions", test_later="staged transfer test with an inert surrogate wafer"),
                          dict(item="Web geometry (spokes, ring spacing) and tension for the scaffolds", why="no dimensions on file; library values", test_later="FEM and heat-spreading model of the actual web"),
                          dict(item="Cost, footprint and build time of each architecture", why="not modelled: only As loss, energy, throughput, inventory and hazard", test_later="vendor quotes for public tools; estimates for the designs")]
    json.dump(o, open(W + "/ck/vessel_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/vessel_results.json", 0o600); return o
if __name__ == "__main__":
    o = main
    for cs in CS:
        a = o["architectures"][cs]; print(cs, {n[:28]: (round(r["good_film"], 2), round(r["score"], 2)) for n, r in a["rows"].items}, a["winner"], round(a["his_over_public"], 2))
    print(json.dumps(o["vessels"]["mid"], default=str)[:600]); print(o["spin"]["mid"]["by_solvent"]["bismuth flux (liquid metal)"]); print(o["spin"]["mid"]["vortex"]); print(o["canals"]["mid"]["best_N"], o["canals"]["mid"]["energy"]); print(o["staged_paths"])
