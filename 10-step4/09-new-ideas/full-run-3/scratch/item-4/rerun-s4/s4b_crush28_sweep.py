#!/usr/bin/env python3
"""MAX STEP 4 integration of  'crush the 2.8' with the standing 'all sizes / shapes / dimensions' rule ().
Sweeps lane rate x WDM count x coupling geometry (edges, vertical, the pillar shapes) x die size x memory-feed source,
worst/mid/best. Model values (A); PUBLIC baselines marked. TwinPath/HoldGate add no bandwidth: TwinPath only shortens flight.
Achieved read bandwidth = min(link capacity, power-limited capacity, memory feed), and 0 if the optical budget does not close."""
import json, math, os, itertools, collections
W = os.path.dirname(os.path.abspath(__file__)); CS = ["worst", "mid", "best"]
HBM4 = 2.8  # TB/s PUBLIC (Micron)
RATES = [16, 25, 32, 50, 56, 64, 100, 112, 128, 200]          # Gb/s per wavelength
LAMS = [4, 8, 16, 24, 32, 48, 64]                              # WDM wavelengths per waveguide
DIES = [6, 8, 10, 12, 14, 16, 20]                              # mm die edge
GEOM = {  # coupling geometry: kind, edges, area fraction usable, coupling loss dB, density factor (A)
 "edge x1": ("edge", 1, 0, 1.5, 1.0), "edge x2": ("edge", 2, 0, 1.5, 1.0), "edge x4": ("edge", 4, 0, 1.5, 1.0),
 "vertical area-array (through-stack)": ("area", 0, 0.30, 2.5, 1.0),
 "the pillar, single centre round (to ~1/3 depth)": ("area", 0, 0.10, 2.0, 1.0),
 "the pillars, many small round": ("area", 0, 0.25, 2.2, 1.0),
 "the pillars, many small square": ("area", 0, 0.28, 2.4, 1.05),
 "the pillars, many small triangle": ("area", 0, 0.22, 2.8, 0.95),
 "the pillars, many small V": ("area", 0, 0.20, 3.0, 0.9),
 "the pillars, many small O (hollow, coolant core)": ("area", 0, 0.22, 2.6, 1.0),
}
P = {  # per-case physics/engineering assumptions (A); PUBLIC anchors in the companion file
 "worst": dict(T=93, pitch_edge=0.127, pitch_area=0.25, dens_edge=0.9, dens_area=0.15, pJ=5.0, ring=5.0, base_loss=11.0, laser=10.0, sens32=-10.0, ovh=1.12, pcap=25.0, feed_his=0.6, feed_pub=2.0),
 "mid":   dict(T=66, pitch_edge=0.050, pitch_area=0.10, dens_edge=1.5, dens_area=0.50, pJ=2.0, ring=2.0, base_loss=8.5, laser=10.0, sens32=-12.0, ovh=1.08, pcap=35.0, feed_his=2.0, feed_pub=3.5),
 "best":  dict(T=55, pitch_edge=0.025, pitch_area=0.05, dens_edge=3.0, dens_area=1.50, pJ=0.6, ring=1.0, base_loss=6.0, laser=10.0, sens32=-13.0, ovh=1.06, pcap=50.0, feed_his=5.0, feed_pub=6.0),
}
FEEDS = {"the optical store (HoldGate array)": "feed_his", "PUBLIC-direction route: optical link to standard DRAM dies (pointer)": "feed_pub"}
def derate(T, cs):  # same rule as s4b_c2c.thermal_derate
    k = {"worst": 0.012, "mid": 0.008, "best": 0.005}[cs]; return max(0.70, 1.0 - k * max(T - 70.0, 0.0))
def one(cs, rate, lam, gname, die, feed_key):
    a = P[cs]; kind, edges, af, cl, dfac = GEOM[gname]; der = derate(a["T"], cs)
    if kind == "edge":
        guides = int(edges * die / a["pitch_edge"]); dens_cap = a["dens_edge"] * edges * die * dfac  # Tb/s per direction-equivalent
    else:
        guides = int(af * die * die / (a["pitch_area"] ** 2)); dens_cap = a["dens_area"] * af * die * die * dfac / 0.30
    raw = guides * lam * rate * der / 1000.0                     # Tb/s
    link = min(raw, dens_cap * 1.5)                              # read + write side
    loss = a["base_loss"] + cl + 0.5 * math.log2(max(lam, 1))   # more wavelengths -> more mux loss
    sens = a["sens32"] + 10 * math.log10(rate / 32.0) * 0.8     # faster lanes need more light
    closes = a["laser"] - loss >= sens + 1.0
    pj = a["pJ"] * (rate / 64.0) ** 0.3
    tuning_W_per_Tbps = (a["ring"] / 1000.0) * (1000.0 / rate) * (1 + 0.02 * max(a["T"] - 25, 0))
    pow_cap = a["pcap"] / (pj + tuning_W_per_Tbps)               # Tb/s (pJ/b == W per Tb/s)
    total = min(link, pow_cap) / a["ovh"] if closes else 0.0
    read_TBps = total / 1.5 / 8.0                                # 2/3 read, 1/3 write
    feed = a[feed_key]
    ach = min(read_TBps, feed)
    lim = "budget does not close" if not closes else min([("link lanes/density", link / a["ovh"] / 12.0), ("power cap", pow_cap / a["ovh"] / 12.0), ("memory feed", feed)], key=lambda x: x[1])[0]
    return dict(rate=rate, lam=lam, geom=gname, die=die, guides=guides, lanes=guides * lam, read_TBps=round(ach, 3), link_read_TBps=round(read_TBps, 3), limiter=lim, closes=closes, margin_dB=round(a["laser"] - loss - sens, 1), power_W=round(min(total * a["ovh"], pow_cap) * (pj + tuning_W_per_Tbps), 1))
def uncapped(cs):
    keep = P[cs]["pcap"]; P[cs]["pcap"] = 1e9
    try:
        rows = [one(cs, r, l, g, d, "feed_pub") for r, l, g, d in itertools.product(RATES, LAMS, GEOM, DIES)]
    finally:
        P[cs]["pcap"] = keep
    b = max(rows, key=lambda x: x["link_read_TBps"])
    return dict(link_read_TBps=b["link_read_TBps"], rate=b["rate"], lam=b["lam"], geom=b["geom"], die=b["die"], lanes=b["lanes"], power_W_needed=b["power_W"])
def breakeven_pJ(cs, target_TBps):
    a = P[cs]; tb = target_TBps * 12.0 * a["ovh"]  # Tb/s total read+write incl. overhead
    return round(a["pcap"] / tb, 3)
def run:
    out = {}
    for cs in CS:
        out[cs] = {}
        for fname, fk in FEEDS.items:
            rows = [one(cs, r, l, g, d, fk) for r, l, g, d in itertools.product(RATES, LAMS, GEOM, DIES)]
            beat = [x for x in rows if x["read_TBps"] > HBM4]; dbl = [x for x in rows if x["read_TBps"] >= 2 * HBM4]
            best = max(rows, key=lambda x: (x["read_TBps"], -x["power_W"]))
            lims = collections.Counter(x["limiter"] for x in rows)
            geo_best = {g: max((x for x in rows if x["geom"] == g), key=lambda x: x["read_TBps"])["read_TBps"] for g in GEOM}
            link_only = max(x["link_read_TBps"] for x in rows)
            out[cs].setdefault("_extra", dict(power_uncapped_best=uncapped(cs), pJ_needed_to_beat_2p8=breakeven_pJ(cs, HBM4), pJ_needed_to_double=breakeven_pJ(cs, 2 * HBM4), link_power_cap_W=P[cs]["pcap"], pJ_assumed_at_64G=P[cs]["pJ"]))
            out[cs][fname] = dict(configs=len(rows), beat_2p8=len(beat), double_5p6=len(dbl), best=best, limiter_counts=dict(lims), best_by_geometry=geo_best, best_link_alone_TBps=link_only, feed_cap_TBps=P[cs][fk])
    return out
def tests(o):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    t("worst/mid/best present", set(o) == set(CS))
    t("achieved never exceeds the memory feed", all(v["best"]["read_TBps"] <= v["feed_cap_TBps"] + 1e-9 for c in o.values for k, v in c.items if k != "_extra"))
    t("sweep covers all dimensions", all(v["configs"] == len(RATES) * len(LAMS) * len(GEOM) * len(DIES) for c in o.values for k, v in c.items if k != "_extra"))
    t("the mid store cannot beat 2.8 (feed 2.0 < 2.8) -- honest", o["mid"]["the optical store (HoldGate array)"]["beat_2p8"] == 0)
    t("best case with the store can beat 2.8", o["best"]["the optical store (HoldGate array)"]["beat_2p8"] > 0)
    return T
if __name__ == "__main__":
    o = run; T = tests(o)
    json.dump(dict(res=o, tests=T, dims=dict(rates=RATES, lams=LAMS, dies=DIES, geoms=list(GEOM))), open(os.path.join(W, "ck", "crush28_sweep_main.json"), "w"), indent=1)
    print(f"tests {sum(ok for _, ok in T)}/{len(T)}")
    for cs in CS:
        print(cs, "extra", o[cs]["_extra"])
        for f, v in o[cs].items:
            if f == "_extra": continue
            b = v["best"]; print(cs, f[:22], "beat", v["beat_2p8"], "dbl", v["double_5p6"], "/", v["configs"], "best", b["read_TBps"], b["rate"], b["lam"], b["geom"], b["die"], b["lanes"], b["power_W"], "linkalone", v["best_link_alone_TBps"], v["limiter_counts"])
