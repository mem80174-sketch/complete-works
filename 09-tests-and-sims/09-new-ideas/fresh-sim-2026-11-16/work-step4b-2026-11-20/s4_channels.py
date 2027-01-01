#!/usr/bin/env python3
"""STEP 4 add-on (project ): coated cooling / light channels inside the tree / vein / root / helix channel designs.
The earlier words (earliest dates): leaf veins and the many design options (#0803, ); helix concepts for structure, fluid, bit, light, power transfer, heating and cooling (#0910, ); all trees, plants, roots, helices (#0911, );
tiers by ease of making: '' (#0918, ); inverted roots / tree veins / helices with marked paths, pre-planned or magnetic (#0974, ). The shape library is BIOMIMETIC-LIBRARIES-2026-11-18.md (T2 sympodial, T4 dichotomous H-tree, R11 cluster root, R1 taproot, helix families).
Model: fluid channels (real Hagen-Poiseuille, laminar Nu, slip-length coating formula, fouling resistance, Dean-flow helix), light channels (mirror-coating reflectance per bounce and bend), magnetic / pre-planned path routing for flakes (#0974). Maldistribution and Dean constants are assumptions (A). worst / mid / best."""
import os, sys, json, math
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); CS = ("worst", "mid", "best")
CASE = dict(worst=dict(mu=3e-3, b=0.05e-6, Rf_c=4e-6, R=0.90, bend=0.03, md_straight=1.35, md_tree=1.15, md_vein=1.08, dean=0.5, loadL=1.0),
            mid=dict(mu=1e-3, b=0.5e-6, Rf_c=2e-6, R=0.98, bend=0.01, md_straight=1.25, md_tree=1.08, md_vein=1.04, dean=1.0, loadL=1.0),
            best=dict(mu=5e-4, b=3e-6, Rf_c=5e-7, R=0.995, bend=0.003, md_straight=1.15, md_tree=1.03, md_vein=1.01, dean=1.5, loadL=1.0))
RHO, K, CP, RF_BARE = 1000.0, 0.6, 4180.0, 5e-6
def network(shape, cs, q_W_cm2, coated, helix_turns=0):
    c = CASE[cs]; Q = q_W_cm2 * 1.0; dTf = 10.0; V = Q / (RHO * CP * dTf); mu = c["mu"]
    D = 100e-6; L = 10e-3; N = 100; Nu = 4.36; h = Nu * K / D
    b = c["b"] if coated else 0.0; slip = 1 + 8 * b / D                                          # pipe slip: flow per pressure rises by 1 + 8 b / D
    Rf = c["Rf_c"] if coated else RF_BARE
    def dp_leaf(Vch, Dh, Lh): v = Vch / (math.pi / 4 * Dh ** 2); return 128 * mu * Lh * Vch / (math.pi * Dh ** 4) / slip, v
    # leaf array: N parallel microchannels (same for all shapes, circular D for the model)
    dp_l, v = dp_leaf(V / N, D, L); area_wall = N * math.pi * D * L; dT_wall = q_W_cm2 * 1e4 / (h * area_wall / 1e-4)
    # manifold
    if shape == "straight parallel (baseline)": dp_m = 0.0; md = c["md_straight"]; extra = 1.0; nlev = 0
    elif shape == "tree (T4 dichotomous / T2 sympodial, Murray sizing)":
        nlev = 4; dp_m = 0.0; Dk = 1.5e-3; Lk = 8e-3
        for k in range(nlev):
            nk = 2 ** k; Dh = Dk * 2 ** (-k / 3); Lh = Lk * 2 ** (-k / 2); dp_m += dp_leaf(V / nk, Dh, Lh)[0]
        dp_m *= 2.0; md = c["md_tree"]; extra = 1.0                                              # supply and return trees
    elif shape == "leaf-vein network (reticulate, loops)":
        nlev = 4; dp_m = 0.0; Dk = 1.5e-3; Lk = 8e-3
        for k in range(nlev):
            nk = 2 ** k; Dh = Dk * 2 ** (-k / 3); Lh = Lk * 2 ** (-k / 2); dp_m += dp_leaf(V / nk, Dh, Lh)[0]
        dp_m *= 2.0 * 0.85; md = c["md_vein"]; extra = 1.0                                       # cross-links share flow: 15% lower manifold drop (A)
    elif shape == "cluster-root pin patch (R11) under the hot spot":
        nlev = 3; dp_m = 0.0; Dk = 1.5e-3; Lk = 6e-3
        for k in range(nlev):
            nk = 2 ** k; dp_m += dp_leaf(V / nk, Dk * 2 ** (-k / 3), Lk * 2 ** (-k / 2))[0]
        dp_m *= 2.0; md = c["md_tree"]; area_wall *= 2.0; dT_wall /= 2.0; dp_l *= 1.8; extra = 1.0   # twice the wetted area, 1.8x leaf drop (A)
    elif shape.startswith("helix"):
        turns = helix_turns or 2; Dc = 8e-3; De = (RHO * v * D / mu) * math.sqrt(D / Dc)                   # Dean number of the leaf channel coiled at diameter 8 mm
        nus = 1 + 0.1 * c["dean"] * math.sqrt(max(De, 0)); fr = 1 + 0.02 * c["dean"] * max(De, 0) ** 0.6
        dT_wall /= nus; dp_l *= fr; dp_m = 0.0; md = c["md_tree"]; nlev = 0
    dp = dp_l + dp_m; P = dp * V; dTf_eff = dTf / 2.0                                                    # mean fluid temperature rise seen by the wall (half of the inlet-outlet rise)
    dT_foul = q_W_cm2 * 1e4 * Rf
    dT_hot = (dT_wall + dTf_eff) * md + dT_foul
    return dict(pump_W=P, pump_over_heat=P / Q, dp_kPa=dp / 1e3, dT_wall=dT_wall, dT_fluid_mean=dTf_eff, dT_foul=dT_foul, maldistribution=md, dT_hot=dT_hot, dp_manifold_share=dp_m / dp if dp else 0.0)
SHAPES = ["straight parallel (baseline)", "tree (T4 dichotomous / T2 sympodial, Murray sizing)", "leaf-vein network (reticulate, loops)", "cluster-root pin patch (R11) under the hot spot", "helix (single coil of the leaf channels)"]
def light_channels(cs):
    c = CASE[cs]; out = []
    bare_R = {"worst": 0.80, "mid": 0.85, "best": 0.90}[cs]                                              # uncoated wall (oxide / bare metal) reflectance (A)
    for sh, Lp, bends, D_ch, theta, coil in (("straight channel", 20e-3, 0, 100e-6, 0.05, 1.0), ("tree path (4 levels, 4 bends)", 20e-3, 4, 60e-6, 0.05, 1.0), ("leaf-vein path (4 levels + loops)", 24e-3, 4, 60e-6, 0.05, 1.0), ("helix path (2 turns, coil dia 8 mm)", 20e-3 + 2 * math.pi * 4e-3, 0, 100e-6, 0.05, 1.5)):
        N_b = Lp * theta / D_ch * coil                                                                    # wall hits per path (rays at angle theta; coiling raises the hit rate)
        for lab, R in (("uncoated", bare_R), ("coated (mirror)", c["R"])):
            T = (R ** N_b) * ((1 - c["bend"]) ** bends)
            out.append(dict(path=sh, coating=lab, reflectance=R, wall_hits=N_b, transmission=T))
    return out
def routing(cs):
    c = CASE[cs]; import s4_bas as BS; F_m = BS.route6(cs)["coated"]["force_N"]; eta = c["mu"]; r = 0.6e-6; res = {}
    for vflow in (0.3e-3,):
        Fd = 6 * math.pi * eta * r * vflow; ratio = F_m / Fd; p_mag = 0.5 + 0.5 * math.tanh(ratio)
        p_plan = {"worst": 0.80, "mid": 0.95, "best": 0.995}[cs]                                         # pre-planned hydraulic split (marked paths by channel resistance) (A)
        for depth in (4, 6, 8): res[depth] = dict(flow_mm_s=vflow * 1e3, magnetic_force_over_drag=ratio, p_junction_magnetic=p_mag, p_junction_preplanned=p_plan, reach_blind=0.5 ** depth, reach_magnetic=p_mag ** depth, reach_preplanned=p_plan ** depth, reach_both=(1 - (1 - p_mag) * (1 - p_plan)) ** depth)
    return res
PUMP = {"AI-stack combine flagship": 0.05, "Syldrun / security side": 0.05, "CPU": 0.05, "GPU": 0.06, "HBM": 0.05, "optical memory": 0.03, "racks": 0.08, "cooling": 0.35, "materials": 0.0, "qubits": 0.01,
        "PPA-1 Starhitch/Lifehaven tow": 0.03, "PPA-2 Pykrete-X ice module": 0.04, "PPA-3 hull": 0.01, "PPA-4 Wellspring campus": 0.06, "PPA-5 Sunreach orbital": 0.04, "PPA-6 Swiftforge fab": 0.03}   # share of the load energy spent pumping coolant (A)
def all_inv:
    fl = json.load(open(W + "/ck/flow_results.json"))["E5_net_balance"]; hl = json.load(open(W + "/ck/heatlight_results.json"))["C"]; res = {}
    sav = {}
    for cs in CS:
        base = network("straight parallel (baseline)", cs, 100.0, False); best = min((network(sh, cs, 100.0, True) for sh in SHAPES), key=lambda x: x["pump_W"])
        bs = min(SHAPES, key=lambda sh: network(sh, cs, 100.0, True)["pump_W"]); sav[cs] = (1 - best["pump_W"] / base["pump_W"], bs, 1 - best["dT_hot"] / base["dT_hot"])
    for dn, ps in PUMP.items:
        res[dn] = {}
        for cs in CS:
            cut = hl[dn][cs]["cut_with_heat_conversion"]; s = ps * sav[cs][0]; rem = (1 - cut) * (1 - s)
            res[dn][cs] = dict(pump_share=ps, pump_saving=sav[cs][0], saving_of_load=s, cut_with_channels=1 - rem, cut_before=cut, best_shape=sav[cs][1])
    return res, sav
if __name__ == "__main__":
    out = dict(fluid={}, light={}, routing={}, A_bas={}, params=dict(CASE=CASE, PUMP=PUMP))
    for cs in CS:
        out["fluid"][cs] = {sh + (" | coated" if co else " | bare"): network(sh, cs, 100.0, co) for sh in SHAPES for co in (False, True)}
        out["light"][cs] = light_channels(cs); out["routing"][cs] = routing(cs)
        out["A_bas"][cs] = {sh + (" | coated" if co else " | bare"): network(sh, cs, 50.0, co) for sh in SHAPES for co in (False, True)}
    out["all_inventions"], out["best_saving"] = all_inv
    out["carry_forward"] = [dict(item="Real channel geometry from the tree / vein / root / helix designs (dimensions, branching rules, coil pitch)", why="the record names the shapes but gives no dimensions; library shapes with textbook sizing used", test_later="CFD of the actual geometries"),
                            dict(item="Coating durability (slip surfaces, mirror coatings, anti-fouling) under flow and temperature", why="slip lengths and fouling resistances are assumptions (A); public slip surfaces often fail with bubbles", test_later="coating life tests"),
                            dict(item="Helix variants (double, triple and higher; all animal / insect / human helices, #0911)", why="only a single-coil Dean-flow model is run here", test_later="family sweep over helix number and pitch"),
                            dict(item="Ease-of-making tiers for the shapes (#0918: the tree may be very hard to make)", why="needs a manufacturing-difficulty scale", test_later="tier the shapes by build difficulty with the BAs / Swiftforge routes")]
    json.dump(out, open(W + "/ck/channels_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/channels_results.json", 0o600); print("done")
