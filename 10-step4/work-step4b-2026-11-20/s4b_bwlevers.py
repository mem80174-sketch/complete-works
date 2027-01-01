#!/usr/bin/env python3
"""MAX STEP 4 (): every lever to add chip-to-memory optical bandwidth, the full combined stack, optical-improvement
methods, and the free (non-lab) physics tests. Model values (A); PUBLIC anchors marked. worst/mid/best everywhere.
Bottom-up energy per bit (laser from link budget / wall-plug efficiency + modulator + receiver + SerDes/clocking + FEC + ring tuning),
WDM limited by ring FSR and crosstalk, PAM-4 sensitivity penalty, thermal derate, link power cap, and the optical-store feed limit.
optional-engineering options are coded S1..S5 only; their descriptions live in the sealed file, not here."""
import json, math, os, itertools, collections
W = os.path.dirname(os.path.abspath(__file__)); CS = ["worst", "mid", "best"]
HBM4 = 2.8  # TB/s PUBLIC (Micron HBM4, 2048 pins x >11 Gb/s); a peak, one direction at a time
GEOM = {  # same geometries as s4b_crush28_sweep: kind, edges, area fraction, coupling loss dB, density factor, the?
 "edge x1": ("edge", 1, 0, 1.5, 1.0, False), "edge x2": ("edge", 2, 0, 1.5, 1.0, False), "edge x4": ("edge", 4, 0, 1.5, 1.0, False),
 "vertical area-array (through-stack)": ("area", 0, 0.30, 2.5, 1.0, False),
 "the pillar, single centre round (to ~1/3 depth)": ("area", 0, 0.10, 2.0, 1.0, True),
 "the pillars, many small round": ("area", 0, 0.25, 2.2, 1.0, True),
 "the pillars, many small square": ("area", 0, 0.28, 2.4, 1.05, True),
 "the pillars, many small triangle": ("area", 0, 0.22, 2.8, 0.95, True),
 "the pillars, many small V": ("area", 0, 0.20, 3.0, 0.9, True),
 "the pillars, many small O (hollow, coolant core)": ("area", 0, 0.22, 2.6, 1.0, True),
}
B = {  # base per case (A); PUBLIC anchors: Intel OCI ~5 pJ/b (2024), roadmap ~3; ring drift ~0.07-0.1 nm/K; 200 GHz grids
 "worst": dict(T=93, pitch_edge=0.127, pitch_area=0.25, dens_edge=0.9, dens_area=0.15, base_loss=11.0, laser_max=10.0, sens32=-10.0, ovh=1.12, pcap=25.0,
               eta=0.08, mod_fJ=300, rx_fJ=500, serdes=2.5, ws=1.0, fec=0.30, ring_mW=5.0, FSR=12.0, Q=5000,
               banks=32, width=128, fGHz=1.17, e_store=2.0, mem_cap=15.0),
 "mid":   dict(T=66, pitch_edge=0.050, pitch_area=0.10, dens_edge=1.5, dens_area=0.50, base_loss=8.5, laser_max=10.0, sens32=-12.0, ovh=1.08, pcap=35.0,
               eta=0.15, mod_fJ=100, rx_fJ=250, serdes=1.0, ws=0.35, fec=0.15, ring_mW=2.0, FSR=20.0, Q=8000,
               banks=64, width=256, fGHz=0.98, e_store=1.0, mem_cap=20.0),
 "best":  dict(T=55, pitch_edge=0.025, pitch_area=0.05, dens_edge=3.0, dens_area=1.50, base_loss=6.0, laser_max=10.0, sens32=-13.0, ovh=1.06, pcap=50.0,
               eta=0.25, mod_fJ=30, rx_fJ=80, serdes=0.3, ws=0.10, fec=0.05, ring_mW=1.0, FSR=30.0, Q=12000,
               banks=128, width=256, fGHz=1.22, e_store=0.3, mem_cap=30.0),
}
LAMBDA0 = 1310.0; GHZ_PER_NM = 3e8 / (LAMBDA0 * 1e-9) ** 2 * 1e-9 * 1e-9  # ~175 GHz per nm (O-band)
# ---- levers: (label, origin, per-case effect) ----
LEV = {
 "P1": ("more lanes: 2x tighter waveguide/fibre pitch and 2x density", "PUBLIC direction"),
 "P3": ("more colours: large-FSR rings / cascaded filters (FSR x1.6)", "PUBLIC direction"),
 "P4": ("PAM-4 modulation (2 bits per symbol; +4.8 dB sensitivity penalty, FEC energy, +3% overhead)", "PUBLIC"),
 "P5": ("polarisation multiplexing (x2 lanes per colour; +0.7 dB loss)", "PUBLIC"),
 "P6": ("comb laser / better wall-plug efficiency (x1.8)", "PUBLIC direction"),
 "P7": ("athermal / low-power-tuned rings (tuning power x0.25)", "PUBLIC direction"),
 "P8": ("wide-and-slow lanes, no SerDes, forwarded clock (only lanes <=32 Gb/s)", "PUBLIC direction"),
 "P9": ("lower-loss couplers and waveguides (-2 dB)", "PUBLIC direction"),
 "P11": ("raise the link power budget (+43%, e.g. 35 -> 50 W mid; needs the heat removed)", "engineering choice"),
 "P12": ("more optical-store banks (x2)", "the store, generic lever"),
 "P13": ("lower optical-store energy per bit (x0.5)", "the store, generic lever"),
 "H1": ("the pillar / prism vertical light-in shapes (geometry set = the pillars)", "the"),
 "H2": ("TwinPath (shortens flight time; adds no bandwidth)", "the"),
 "H3": ("HoldGate store stacked in the HBM layers (store layers x2)", "the"),
 "H4": ("the cooling family + spreader (direct holes, aimable nozzles, egg/tight enclosure, BAs/enriched c-BN): die T down", "the (public materials)"),
 "H5": ("the TS-M02 TIR-safe spacer on prism/pillar faces (-0.5 dB coupling)", "the"),
 "H6": ("the speed-boost / slow-down scheduling (effective, bursty traffic only; not peak)", "the"),
 "H7": ("the energy-saving combos freeing power for the link (+10/15/20% budget)", "the"),
 "S1": ("sealed option S1", "OPTIONAL (sealed)"), "S2": ("sealed option S2", "OPTIONAL (sealed)"), "S3": ("sealed option S3", "OPTIONAL (sealed)"),
 "S4": ("sealed option S4", "OPTIONAL (sealed)"), "S5": ("sealed option S5", "OPTIONAL (sealed)"),
 # the answers (, ): registered as knobs only. No numeric effect until a proper sim. Do not treat as sealed S1/S2.
 "HS1": ("the optical-store read-out into a smart processing stage (); routes best/user-custom, boost/slow, one or more targets. Needs a proper sim — no number assigned yet.", "the"),
 "HS2": ("the link-sharing / routing (): rotate, maze, prism bounce, hi/low short/long split, spun, cycled, held to walls ready to shoot in order, connected split-box sorts and applies, tree/vein roots. Needs a proper sim — no number assigned yet.", "the"),
 "HD1A": ("the D1 second stack in that spot (, kept ). Needs a proper sim — no number assigned yet. Caveat note only, not a result: not a clean 2x; power/heat/SerDes limited.", "the"),
 "HD1B": ("the D1 compression and folding methods (, kept ). Needs a proper sim — no number assigned yet. Caveat note only, not a result: effective throughput on compressible data only, not a raw-rate guarantee.", "the"),
 "HD1C": ("the D1 pocket boosts and regulators along the path, best shapes/sizes (; the earlier boost/slow and pocket concept applied here). Needs a proper sim — no number assigned yet. Burst/regulation, not peak TB/s.", "the"),
 "HD1D": ("the D1 QR codes and the concept behind them (dense 2D encoding / error-correction / addressing), plus tweaks from the things (). Needs a proper sim — no number assigned yet. QR/2D encoding is public as a general concept; no specific new tweak was named or invented here.", "the"),
 "HD1E": ("the D1 short-lived temps that vanish or fade on their own to extend the pocket boost a bit further (). Needs a proper sim — no number assigned yet. Caveat note only, not a result: not free energy; creating the temp still costs power; can briefly smooth/extend a burst, not run indefinitely; no perpetual-motion claim.", "the"),
 "HD1F": ("the D1 conduit or charger box that stores, adjusts, boosts, and slows energy/speed, on the tree-vein channels, thin, with reflecting inside to focus energy (). Needs a proper sim — no number assigned yet. Caveat note only, not a result: a buffer/regulator stores and reshapes flow, but does not create extra energy.", "the"),
 "HD1G": ("the D1 small power cube (any best shape) chargeable by any of the things or sources, a shared buffer/store to help all the inventions (). Needs a proper sim — no number assigned yet. Caveat note only, not a result: a store supplies only what was charged in; no free gain, no perpetual-motion.", "the"),
 "HD1H": ("the D1  or concentrate a beam of energy (). Needs a proper sim — no number assigned yet. Caveat note only, not a result: focusing raises intensity at a point but does not add total energy; each surface has small losses.", "the"),
 "HD1I": ("the D1 rocket-engine / nozzle concept: take lots in and fire it out, a gather-then-accelerate style applied to the light / data / energy flow (). Needs a proper sim — no number assigned yet. Caveat note only, not a result: concentrates or accelerates flow but does not add total energy.", "the"),
 "HD1J": ("the D1 extra pathways in the best of the idea shapes and sizes: more parallel channels or paths, using the tree-vein and other geometries (). Needs a proper sim — no number assigned yet. Caveat note only, not a result: adds parallel capacity (real, like more lanes) but limited by power, area, and alignment.", "the"),
 "HD1K": ("the D1 optical spinner: a spinning or rotating optical element to cycle, route, or multiplex (). Needs a proper sim — no number assigned yet. Caveat note only, not a result: spinning can route or multiplex but has mechanical speed limits and does not add raw bandwidth by itself.", "the"),
 "HD1L": ("the D1 meshing teeth/locks that  through, plus swivel teeth that rotate shut once stuff clears the entrance to further compress and shoot it out (); variants: seesaw-style action , whichever works best (). Needs a proper sim — no number assigned yet. Caveat note only, not a result: mechanical squeeze/compression + gating can shape or accelerate flow, or compress compressible data, but does not add total energy; a mechanical swivel has speed limits.", "the"),
 "HC2A": ("the C2 pocket-trigger mode: various speeds (). Needs a proper sim — no number assigned yet. When/how pockets operate; burst/regulation, not a raw-peak TB/s lever.", "the"),
 "HC2B": ("the C2 pocket-trigger mode: trigger when it reaches capacity (). Needs a proper sim — no number assigned yet. When/how pockets operate; burst/regulation, not a raw-peak TB/s lever.", "the"),
 "HC2C": ("the C2 pocket-trigger mode: trigger every time things pass through (). Needs a proper sim — no number assigned yet. When/how pockets operate; burst/regulation, not a raw-peak TB/s lever.", "the"),
 "HC2D": ("the C2 pocket-trigger mode: storing mode (). Needs a proper sim — no number assigned yet. When/how pockets operate; store/burst policy, not a raw-peak TB/s lever.", "the"),
 "HC3": ("the C3 kill-switch energy: low energy, just enough to complete the kill, sized by attack/infection size and speed; when things are marked, a tiny bit of energy pre-stages to the endless store so a teleport-out already has it, not waiting to arrive (). Needs a proper sim — no number assigned yet. Safety / kill-switch energy policy, not a raw-peak TB/s lever. Caveat note only, not a result: not free or endless energy; the store holds what was pre-placed.", "the"),
 "HC4A": ("the C4 burst-timing dimension: by light color (). Needs a proper sim — no number assigned yet. Burst timing / selection, not a raw-peak TB/s lever.", "the"),
 "HC4B": ("the C4 burst-timing dimension: by speed (). Needs a proper sim — no number assigned yet. Burst timing / selection, not a raw-peak TB/s lever.", "the"),
 "HC4C": ("the C4 burst-timing dimension: by any type of weight relevant (). Needs a proper sim — no number assigned yet. Burst timing / selection, not a raw-peak TB/s lever.", "the"),
 "HC4D": ("the C4 burst-timing dimension: by frequency (). Needs a proper sim — no number assigned yet. Burst timing / selection, not a raw-peak TB/s lever.", "the"),
 "HC4E": ("the C4 burst-timing dimension: by priority (). Needs a proper sim — no number assigned yet. Burst timing / selection, not a raw-peak TB/s lever.", "the"),
 "HC4F": ("the C4 burst-timing dimension: by security features (). Needs a proper sim — no number assigned yet. Burst timing / selection, not a raw-peak TB/s lever.", "the"),
 "HC5": ("the C5 rack/stack arrangement: arrange stacks as hexagons or honeycomb, or whatever of the already-stated ideas fits best; try sides, middle, offset; sweep sizes, shapes, configurations, and amounts for best results (). Needs a proper sim — no number assigned yet. Packing / density / layout lever, not a guaranteed mid-2.8 crush. No packing multiplier assigned.", "the"),
 "HD7": ("the D7 kill/duress coverage: applies to any paying user — the company, renters, or both — and always the owner (). Needs a proper sim / policy record — no numeric bandwidth effect assigned. Safety / access-scope choice, not a raw-peak TB/s lever.", "the"),
 "HAB": ("the anatomy / biomimicry inspiration (): add into step 4 all things related to human anatomy, inside and out — named hearts, bladder, intestines, and , applied across the already-stated flow, storage, optical, cooling, and routing concepts in the best shapes and sizes. Needs a proper sim — no number assigned yet. Caveat note only, not a result: this is an inspiration / geometry-source knob, not a raw-peak lever; public anatomy can inspire pumps, regulated storage/release, long channels, and optics, but those are public function classes, not new inventions specified here, and this does not add total energy or a measured TB/s effect.", "the"),
 "HPL1": ("the PL1 reframe (–): instead of conveyor and trays, a rifle-volleys + artillery model — stacked rows and columns of emitters that can volley and/or artillery; volleys can fire at will when wanted or needed; a base layer at the bottom or sides '; artillery fires . : artillery uses the fast lanes because it fires slower; the rest (soldiers/volleys) use the many slow lanes because there are more of them and they fire faster; artillery can fire every ammo type (cluster, explosive, giant slug, and every type of ammo) — a mapping of burst-size/type to lane speed. Needs a proper sim — no number assigned yet. Caveat note only, not a result: maps to parallel many-emitter staggered/timed firing plus mixed lane speeds and burst types; a real parallelism + scheduling picture, but does not add total energy and is still bounded by power, area, and alignment. Ammo types are burst-size or burst-type choices, not free energy. Not an auto-adoption of the public wide-and-slow no-SerDes lever.", "the"),
}
the = ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "HS1", "HS2", "HD1A", "HD1B", "HD1C", "HD1D", "HD1E", "HD1F", "HD1G", "HD1H", "HD1I", "HD1J", "HD1K", "HD1L", "HC2A", "HC2B", "HC2C", "HC2D", "HC3", "HC4A", "HC4B", "HC4C", "HC4D", "HC4E", "HC4F", "HC5", "HD7", "HAB", "HPL1"]
PUB = ["P1", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P11", "P12", "P13"]
SEAL = ["S1", "S2", "S3", "S4", "S5"]  # historical codes only; sealed S1/S2 were NOT chosen (provided the HS1/HS2)
SEAL_NOT_CHOSEN = ["S1", "S2"]  # unapplied; replaced by HS1/HS2
# Future max default: the confirmed knobs including HS1/HS2. Public/engineering levers and D-card choices are NOT auto-applied.
FUTURE_MAX_DEFAULT = list  # H1-H7 + HS1 + HS2 + HD1A-L + HC2A-D + HC3 + HC4A-F + HC5 + HD7 + HAB + HPL1
FUTURE_MAX_EXCLUDE = list(SEAL)  # do not apply optional-engineering sealed options
RATES = [16, 25, 32, 50, 56, 64, 100, 112, 128, 200]; LAMS = [4, 8, 16, 24, 32, 48, 64]; DIES = [6, 8, 10, 12, 14, 16, 20]

def derate(T, cs):
    k = {"worst": 0.012, "mid": 0.008, "best": 0.005}[cs]; return max(0.70, 1.0 - k * max(T - 70.0, 0.0))

def ev(cs, rate, lam, gname, die, lv=frozenset):
    a = B[cs]; kind, edges, af, cl, dfac, the = GEOM[gname]
    if "H1" in lv and not the: return None  # H1 = use the shapes only
    T = a["T"] - ({"worst": 18, "mid": 11, "best": 10}[cs] if "H4" in lv else 0)
    pam = "P4" in lv; bits = 2 if pam else 1; baud = rate / bits; pol = 2 if "P5" in lv else 1
    pf = 0.5 if "P1" in lv else 1.0; df = 2.0 if "P1" in lv else 1.0
    if kind == "edge":
        guides = int(edges * die / (a["pitch_edge"] * pf)); dens = a["dens_edge"] * edges * die * dfac * df
    else:
        af2 = af * (1.10 if ("S3" in lv and the) else 1.0)
        guides = int(af2 * die * die / ((a["pitch_area"] * pf) ** 2)); dens = a["dens_area"] * af2 * die * die * dfac * df / 0.30
    # WDM physics: ring FSR / channel spacing / Lorentzian crosstalk; ring linewidth must pass the symbol bandwidth
    FSR = a["FSR"] * (1.6 if "P3" in lv else 1.0); spacing = FSR / lam
    fwhm = max(LAMBDA0 / a["Q"], baud * 1.0 / GHZ_PER_NM)
    xt = 2.0 / (1.0 + (2.0 * spacing / fwhm) ** 2)
    if 2.0 * math.sqrt(xt) >= 0.95: return dict(closes=False, reason="WDM crosstalk")
    xt_pen = -10.0 * math.log10(1.0 - 2.0 * math.sqrt(xt))
    coup = cl - (0.5 if ("H5" in lv and the) else 0.0) + (0.6 if ("S3" in lv and the) else 0.0)
    loss = a["base_loss"] + coup + 0.5 * math.log2(lam) + (0.7 if pol == 2 else 0.0) - (2.0 if "P9" in lv else 0.0) + xt_pen
    sens = a["sens32"] + 8.0 * math.log10(baud / 32.0) + (4.8 if pam else 0.0)
    launch = sens + loss + 1.0
    if launch > a["laser_max"]: return dict(closes=False, reason="optical budget")
    eta = a["eta"] * (1.8 if "P6" in lv else 1.0) * (1.5 if ("S5" in lv and the) else 1.0)
    e_laser = (10 ** (launch / 10.0)) / eta / rate                       # mW / (Gb/s) = pJ/bit
    e_mod = a["mod_fJ"] * (1.5 if pam else 1.0) / 1000.0
    e_rx = a["rx_fJ"] * (1.6 if pam else 1.0) / 1000.0
    e_ser = (a["ws"] if ("P8" in lv and rate <= 32) else a["serdes"]) + (a["fec"] if pam else 0.0)
    ath = (0.25 if "P7" in lv else 1.0) * (0.6 if "S4" in lv else 1.0)
    e_tune = a["ring_mW"] * (1 + 0.02 * max(T - 25, 0)) * ath / rate
    E = e_laser + e_mod + e_rx + e_ser + e_tune
    ovh = a["ovh"] + (0.03 if pam else 0.0); der = derate(T, cs)
    raw = guides * lam * pol * rate * der / 1000.0                      # Tb/s all lanes
    cap = a["pcap"] * (1.43 if "P11" in lv else 1.0) * ((1 + {"worst": 0.10, "mid": 0.15, "best": 0.20}[cs]) if "H7" in lv else 1.0)
    linkcap = min(raw, dens * 1.5)
    # simultaneous read + half-rate write (stricter than HBM's peak); without S2 the peak equals this
    tot = min(linkcap, cap / E) / ovh; read_sim = tot / 1.5 / 8.0
    read_peak = read_sim
    if "S2" in lv and "HS2" not in lv:
        f_idle = {"worst": 1.0, "mid": 0.5, "best": 0.1}[cs]
        idle_W = (linkcap / 3.0) * (e_laser + e_tune) * f_idle
        read_peak = max(read_sim, min(linkcap * 2 / 3, max(cap - idle_W, 0) / E) / ovh / 8.0)
    layers = 2 if "H3" in lv else 1; banks = a["banks"] * (2 if "P12" in lv else 1) * layers
    wmul = {"worst": 1.5, "mid": 2.0, "best": 3.0}[cs] if ("S1" in lv and "HS1" not in lv) else 1.0
    feed_raw = banks * a["width"] * wmul * a["fGHz"] / 8.0 / 1000.0     # TB/s
    e_st = a["e_store"] * (0.5 if "P13" in lv else 1.0) * (1.2 if ("S1" in lv and "HS1" not in lv) else 1.0)
    feed = min(feed_raw, a["mem_cap"] / e_st / 8.0)
    ach = min(read_peak, feed)
    eff = ach * ({"worst": 1.00, "mid": 1.06, "best": 1.15}[cs] if "H6" in lv else 1.0)
    lim = min([("lanes/density", linkcap / ovh / 12.0 if "S2" not in lv else linkcap * 2 / 3 / ovh / 8.0), ("link power", read_peak if read_peak < min(linkcap / ovh / 12.0, 1e9) else 1e9), ("store feed", feed)], key=lambda x: x[1])[0]
    unquant = [k for k in ("HS1", "HS2", "HD1A", "HD1B", "HD1C", "HD1D", "HD1E", "HD1F", "HD1G", "HD1H", "HD1I", "HD1J", "HD1K", "HD1L", "HC2A", "HC2B", "HC2C", "HC2D", "HC3", "HC4A", "HC4B", "HC4C", "HC4D", "HC4E", "HC4F", "HC5", "HD7", "HAB", "HPL1") if k in lv]
    return dict(closes=True, ach=round(ach, 3), eff=round(eff, 3), link_read=round(read_peak, 3), feed=round(feed, 3), feed_raw=round(feed_raw, 3),
                E=round(E, 3), E_parts=dict(laser=round(e_laser, 3), mod=round(e_mod, 3), rx=round(e_rx, 3), serdes_fec=round(e_ser, 3), tune=round(e_tune, 3)),
                lanes=guides * lam * pol, guides=guides, power_W=round(min(tot * ovh, cap / E) * E, 1), limiter=lim, T=T, xt_pen_dB=round(xt_pen, 2), margin_dB=round(a["laser_max"] - launch, 1),
                rate=rate, lam=lam, geom=gname, die=die,
                needs_sim=bool(unquant), unquantified=unquant)

def best_over(cs, lv, rates=RATES, lams=LAMS, geoms=None, dies=DIES):
    best = None
    for r, l, g, d in itertools.product(rates, lams, geoms or list(GEOM), dies):
        x = ev(cs, r, l, g, d, lv)
        if x and x.get("closes") and (best is None or (x["ach"], -x["power_W"]) > (best["ach"], -best["power_W"])): best = x
    return best

SMALL = dict(rates=[16, 32, 64, 128], lams=[8, 16, 32], geoms=["edge x4", "vertical area-array (through-stack)", "the pillars, many small square"], dies=[14, 20])

def run:
    o = dict(baseline={}, single={}, his_all={}, his_exhaustive={}, combos={}, minsets={}, rate_table={}, lam_table={})
    for cs in CS: o["baseline"][cs] = best_over(cs, frozenset)
    for cs in CS:
        o["single"][cs] = {k: best_over(cs, frozenset([k])) for k in LEV}
    for cs in CS:
        o["his_all"][cs] = best_over(cs, frozenset)
        res = []
        for n in range(len + 1):
            for comb in itertools.combinations(the, n):
                b = best_over(cs, frozenset(comb), **SMALL); res.append((comb, b["ach"] if b else 0.0))
        res.sort(key=lambda x: -x[1]); o["his_exhaustive"][cs] = dict(n=len(res), top=[(list(c), v) for c, v in res[:5]], clears_2p8=sum(1 for _, v in res if v > HBM4))
        def bestsub(base):
            opt = [k for k in ("P4", "P5", "H1", "S3") if k in base]; best = None
            for n in range(len(opt) + 1):
                for drop in itertools.combinations(opt, n):
                    lv = frozenset(k for k in base if k not in drop); b = best_over(cs, lv)
                    if b and (best is None or b["ach"] > best["ach"]): best = dict(b, levers_on=sorted(lv))
            return best
        o["combos"][cs] = {"the only (best subset)": bestsub, "the+public": bestsub(the + PUB), "the+sealed": bestsub(the + SEAL), "all": bestsub(the + PUB + SEAL), "public only": bestsub(PUB)}
    # minimum lever sets that clear 2.8 in each case (exhaustive up to 5 levers, reduced config grid)
    keys = [k for k in LEV if k not in ("H2", "H6")]
    def minsets(cs, target, maxn):
        if o["baseline"][cs]["ach"] > target: return dict(baseline_already_clears=True, count=0, smallest_size=0, sets=[])
        found = []
        for n in range(1, maxn + 1):
            for comb in itertools.combinations(keys, n):
                if any(set(f) <= set(comb) for f in found): continue
                b = best_over(cs, frozenset(comb), **SMALL)
                if b and b["ach"] > target: found.append(comb)
            if found: break
        return dict(baseline_already_clears=False, count=len(found), smallest_size=(len(found[0]) if found else None), sets=[list(f) for f in found])
    for cs in CS:
        o["minsets"][cs] = dict(beat=minsets(cs, HBM4, 6), double=minsets(cs, 2 * HBM4, 6))
    for cs in CS:
        o["rate_table"][cs] = {r: (lambda b: b and b["ach"])(best_over(cs, frozenset, rates=[r])) for r in RATES}
        o["lam_table"][cs] = {l: (lambda b: b and b["ach"])(best_over(cs, frozenset, lams=[l])) for l in LAMS}
    return o

# ---------------- free physics / math tests (no lab) ----------------
def free_tests:
    import numpy as np
    from scipy.special import erfc
    rng = np.random.default_rng(1677)
    out = {}
    # 1) BER: NRZ vs PAM-4, analytic vs Monte Carlo
    def ber_nrz(q): return 0.5 * erfc(q / math.sqrt(2))
    snr_db = 10.0; s = 10 ** (snr_db / 20)
    n = 2_000_000; bits = rng.integers(0, 2, n); x = 2 * bits - 1 + rng.normal(0, 1 / s, n); mc_nrz = float(np.mean((x > 0) != bits))
    sym = rng.integers(0, 4, n); lv = np.array([-3, -1, 1, 3]) / 3.0; y = lv[sym] + rng.normal(0, 1 / s, n)
    dec = np.digitize(y, [-2 / 3, 0, 2 / 3]); gray = np.array([0, 1, 3, 2]); mc_pam = float(np.mean(gray[dec] != gray[sym]) )
    out["ber"] = dict(snr_dB=snr_db, nrz_analytic=ber_nrz(s), nrz_mc=mc_nrz, pam4_symbol_err_mc=mc_pam,
                      pam4_penalty_dB_needed_same_BER=round(20 * math.log10(3), 2), note="PAM-4 eye is 1/3 the NRZ eye: ~9.5 dB electrical, ~4.8 dB optical (PUBLIC rule)")
    # 2) alignment: Gaussian mode overlap loss vs lateral offset
    al = {}
    for name, w0 in [("silicon spot-size converter, w0 1.5 um", 1.5), ("vertical grating / pillar, w0 5 um", 5.0), ("SMF, w0 4.6 um", 4.6)]:
        tol = {db: round(w0 * math.sqrt(-math.log(10 ** (-db / 10))), 3) for db in (0.5, 1.0, 3.0)}
        al[name] = tol
    out["alignment_um_for_loss_dB"] = al
    # 3) ring tuning Monte Carlo: fab variation + temperature swing -> heater power, unlockable share
    rt = {}
    for cs, sig_nm, dT, eff_nm_per_mW, fsr in [("worst", 1.0, 40, 0.1, 12), ("mid", 0.5, 25, 0.25, 20), ("best", 0.25, 15, 0.5, 30)]:
        off = np.abs(rng.normal(0, sig_nm, 200000)) + 0.08 * rng.uniform(0, dT, 200000)
        needed = np.minimum(off, fsr - off)  # can lock to the nearest order (needs wavelength re-mapping)
        p = needed / eff_nm_per_mW
        rt[cs] = dict(mean_mW=round(float(p.mean), 2), p99_mW=round(float(np.percentile(p, 99)), 2), unlockable_share=float(np.mean(needed > fsr / 2 * 0.98)))
    out["ring_tuning_mc"] = rt
    # 4) Shannon sanity: each lane's bits/symbol below capacity at its SNR
    out["shannon"] = {m: {"bits": b, "snr_dB_at_BER_1e-12": round(20 * math.log10(q), 1), "capacity_bits_per_symbol": round(math.log2(1 + q * q), 2), "ok": math.log2(1 + q * q) > b} for m, b, q in [("NRZ", 1, 7.03), ("PAM-4", 2, 3 * 7.03)]}
    # 5) heat flux of the link on the die
    out["heat_flux"] = {cs: round(B[cs]["pcap"] / (1.4 * 1.4), 1) for cs in CS}  # W/cm2 on a 14 mm die
    return out

def tests(o, ft):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    t("baseline mid below 2.8 (consistent with crush sweep)", o["baseline"]["mid"]["ach"] < HBM4)
    t("baseline mid within 25% of the crush sweep mid (1.746)", abs(o["baseline"]["mid"]["ach"] - 1.746) / 1.746 < 0.25)
    t("TwinPath alone adds no bandwidth", all(abs(o["single"][c]["H2"]["ach"] - o["baseline"][c]["ach"]) < 1e-9 for c in CS))
    t("achieved never exceeds store feed", all(v and v["ach"] <= v["feed"] + 1e-9 for c in CS for v in o["single"][c].values))
    t("worst/mid/best present", set(o["baseline"]) == set(CS))
    t("NRZ Monte Carlo BER matches analytic within 20%", abs(ft["ber"]["nrz_mc"] - ft["ber"]["nrz_analytic"]) / ft["ber"]["nrz_analytic"] < 0.2)
    t("alignment tolerance grows with mode size", list(ft["alignment_um_for_loss_dB"].values)[1][1.0] > list(ft["alignment_um_for_loss_dB"].values)[0][1.0])
    t("Shannon sanity holds", all(v["ok"] for v in ft["shannon"].values))
    t("no energy per bit below zero or below the laser floor", all(v and v["E"] > 0 and v["E_parts"]["laser"] > 0 for c in CS for v in o["single"][c].values))
    return T

if __name__ == "__main__":
    o = run; ft = free_tests; T = tests(o, ft)
    json.dump(dict(res=o, free=ft, tests=T, levers=LEV), open(os.path.join(W, "ck", "bwlevers_main.json"), "w"), indent=1, default=str)
    print(f"tests {sum(ok for _, ok in T)}/{len(T)}"); [print("FAIL", n) for n, ok in T if not ok]
    for cs in CS:
        b = o["baseline"][cs]; print(cs, "base", b["ach"], b["E"], b["E_parts"], b["limiter"], b["rate"], b["lam"], b["geom"][:12], b["die"])
        print("  single:", {k: v["ach"] if v else None for k, v in o["single"][cs].items})
        print("  his_all", o["his_all"][cs]["ach"], o["his_all"][cs]["limiter"], "| combos", {k: (v["ach"], v["limiter"], v["E"], v["lanes"], v["power_W"], [x for x in ("P4","P5","H1","S3") if x not in v["levers_on"]]) for k, v in o["combos"][cs].items})
        print("  the exh", o["his_exhaustive"][cs]["clears_2p8"], o["his_exhaustive"][cs]["top"][:2])
        for k in ("beat", "double"):
            m = o["minsets"][cs][k]; print("  minsets", k, m.get("baseline_already_clears"), m["smallest_size"], m["count"], m["sets"][:8])
