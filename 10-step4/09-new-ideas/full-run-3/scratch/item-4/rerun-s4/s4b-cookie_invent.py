#!/usr/bin/env python3
""": FULL invent-from-everything one-unit cookie pass (queued by ).
Honest first-order public physics. Pointers, not proof. No invented watts.
Recapture never exceeds the unused return. Headlines move only on a measured close.
100% the project. review is not a co-inventor. Nothing filed."""
import json, math, sys
from pathlib import Path
from datetime import datetime, timezone, timedelta
HERE = Path(__file__).resolve.parent
PT = timezone(timedelta(hours=-8))
sys.path.insert(0, str(HERE))

ADOPTED = {"energy_door": 1.875, "energy_door_bar": 2.8, "path_cap": 1.167,
           "store_feed": 1.198, "store_feed_generous": 1.258}

# Cookie layers assembled ONLY from the already-logged pieces (source tags = the earliest on-record ids).
LAYERS = [
 ("outer door shell", ["HFEEDDR1 #149 ", "superconductor outside of door "], "door"),
 ("inner door / store core", ["HSTOMAX1 #147", "semi/silver/combo inside ", "HSTOADJ1 store next to path ", "HMINISTO1 mini-stores "], "store"),
 ("path / lanes", ["TwinPath 0/1 split #8 (12 Nov)", "HOPENLANE1 ", "HANGLE1 ", "HPATHDRV1 ", "HLANEASN1 ", "HTHROTL1 #148"], "path"),
 ("short internal links", ["HSOLIDWG1  (all-solid or combo)", "HCAMPATH1 "], "path"),
 ("converters / prism pair", ["prism-converter pair #96 ", "HCONV1/HPCONV1"], "path"),
 ("feed", ["HWALLFD1 ", "HDVPOW1 #150"], "door"),
 ("cooling", ["HHEXTILE1 ", "HBIDICOOL1", "HIMMERS1", "HSYSCOOL1", "HGCOOL1", "HPCM1"], "heat"),
 ("recapture", ["HRECAP1 ", "HHARV1", "HREUSE1"], "heat"),
 ("control layer", ["HSYLCTL1 Syldrun (/)"], "control"),
 ("packing", ["HCOOKIE1 ", "HMAXPACK1 ", "HHEXBOX1 #152", "HCONRACK1 #153", "HSPHERE1 #154"], "pack"),
]

CASES = {
 # length ratio, hops dropped, per-hop loss, length-loss fraction, die area cm2 (monolithic), defect density /cm2,
 # power W, cooler limit W/cm2, recap efficiency of unused return
 "worst": dict(Lr=0.6, hops=1, hop=0.01, l0=0.10, area=8.0, D=0.20, P=2000, qmax=100, rec=0.05),
 "mid":   dict(Lr=0.25, hops=2, hop=0.02, l0=0.15, area=4.0, D=0.10, P=2000, qmax=300, rec=0.15),
 "best":  dict(Lr=0.10, hops=3, hop=0.03, l0=0.20, area=2.0, D=0.05, P=2000, qmax=1000, rec=0.30),
}
BASE_HOPS = 4

def case(c):
    eta0 = (1 - c["l0"]) * (1 - c["hop"]) ** BASE_HOPS
    eta1 = (1 - c["l0"] * c["Lr"]) * (1 - c["hop"]) ** (BASE_HOPS - c["hops"])
    assert eta1 <= 1.0
    # heat: same power on area shrunk by Lr^2 (planar) -> flux scales 1/Lr^2
    A0 = c["area"] / (c["Lr"] ** 2)  # multi-part footprint before collapse
    q0 = c["P"] / A0
    q1 = c["P"] / c["area"]
    cool_ok = q1 <= c["qmax"]
    # yield: Poisson Y = exp(-D*A) (public). Monolithic area vs chiplets of area/4 with known-good-die
    y_mono = math.exp(-c["D"] * c["area"])
    y_chip = math.exp(-c["D"] * c["area"] / 4)
    # recapture: unused return = P*(1-eta1) lost energy; recaptured <= that
    unused = c["P"] * (1 - eta1)
    recaptured = unused * c["rec"]
    assert recaptured <= unused
    return {
        "eta_before": round(eta0, 4), "eta_after": round(eta1, 4),
        "eta_gain_ratio": round(eta1 / eta0, 4),
        "flux_before_W_cm2": round(q0, 2), "flux_after_W_cm2": round(q1, 2),
        "flux_multiplier": round(q1 / q0, 2), "cooler_limit_W_cm2": c["qmax"], "cooling_ok": cool_ok,
        "yield_monolithic": round(y_mono, 4), "yield_per_chiplet_quarter": round(y_chip, 4),
        "serviceability": "one bad part scraps the whole unit unless repair/spare lanes are designed in",
        "unused_return_W": round(unused, 1), "recaptured_W": round(recaptured, 1),
        "recapture_le_unused": recaptured <= unused,
    }

def packing(room=(10, 8, 3), unit=(0.30, 0.30, 0.05), phi=0.25, unit_kw=2.0, cool_kw=400, feed_kw=300):
    vr = room[0]*room[1]*room[2]; vu = unit[0]*unit[1]*unit[2]
    ng = int(phi * vr / vu); nt = int(cool_kw / unit_kw); npw = int(feed_kw / unit_kw)
    n = min(ng, nt, npw)
    bind = {ng: "geometry", nt: "cooling", npw: "power-feed"}[n]
    return {"N_geom": ng, "N_thermal": nt, "N_power": npw, "N": n, "binds": bind}

def headline_check(results):
    # The cookie improves internal interconnect efficiency. It does NOT supply energy, and none of the
    # adopted headlines are defined on these illustrative cases. So no headline may move.
    return {k: {"value": v, "moved": False, "status": "needs_measurement"} for k, v in ADOPTED.items}

def selftest(r):
    for k, v in r["cases"].items:
        assert v["eta_after"] >= v["eta_before"], k
        assert v["eta_after"] <= 1
        assert v["recapture_le_unused"]
    m = r["cases"]["mid"]
    assert abs(m["flux_multiplier"] - 16.0) < 1e-6
    assert r["packing_mid"]["N"] == 150 and r["packing_mid"]["binds"] == "power-feed"
    assert all(not h["moved"] for h in r["headlines"].values)
    return True

def main:
    res = {"written": datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT, America/Los_Angeles"),
           "source_go": "", "queued_by": "",
           "layers": [{"layer": a, "his_pieces": b, "bounded_by": c} for a, b, c in LAYERS],
           "cases": {k: case(c) for k, c in CASES.items},
           "case_inputs": CASES,
           "packing_mid": packing,
           "packing_with_wall_feed_double": packing(feed_kw=600),
           "packing_with_wall_feed_and_cooling_double": packing(feed_kw=600, cool_kw=800),
           }
    res["headlines"] = headline_check(res)
    res["selftest"] = selftest(res)
    res["verdict"] = ("The one-unit cookie is a real direction: in every case it raises internal interconnect efficiency "
        "and cuts latency, always under 100%. Costs grow with it: heat flux rises (mid 16x), monolithic yield falls "
        "versus chiplets, and one fault can scrap the unit. Packing per facility is bound by cooling or power-feed, "
        "not by room volume; wall-feed plus more cooling moves the bind but adds no watts. Recapture stays below the "
        "unused return. Energy door 1.875 vs 2.8, path cap 1.167, and store-feed 1.198 / 1.258 do NOT move: "
        "the cookie cuts loss inside the unit but does not supply energy, and no measured close exists. needs_measurement.")
    (HERE / "STEP4--COOKIE-INVENT.json").write_text(json.dumps(res, indent=2))
    md = ["# Full invent-from-everything cookie pass ( queue, run on  GO)", "",
          f"Written: {res['written']}. PRIVATE. NOT A FILING. 100% the project; review is not a co-inventor.", "",
          "## Cookie built only from the logged pieces", ""]
    for L in res["layers"]:
        md.append(f"- **{L['layer']}** ({L['bounded_by']}): " + "; ".join(L["his_pieces"]))
    md += ["", "## Worst / mid / best (public first-order physics, illustrations not measurements)", "",
           "| case | eta before | eta after | flux x | cooling ok | yield mono | yield chiplet | unused W | recaptured W |",
           "|---|---|---|---|---|---|---|---|---|"]
    for k, v in res["cases"].items:
        md.append(f"| {k} | {v['eta_before']} | {v['eta_after']} | {v['flux_multiplier']} | {v['cooling_ok']} | "
                  f"{v['yield_monolithic']} | {v['yield_per_chiplet_quarter']} | {v['unused_return_W']} | {v['recaptured_W']} |")
    md += ["", "## Packing per facility (mid hall illustration)", "",
           f"- Base: {res['packing_mid']}",
           f"- Wall-feed doubled: {res['packing_with_wall_feed_double']}",
           f"- Wall-feed and cooling doubled: {res['packing_with_wall_feed_and_cooling_double']}",
           "", "## Headlines", ""]
    for k, h in res["headlines"].items:
        md.append(f"- {k}: {h['value']} — moved: {h['moved']} ({h['status']})")
    md += ["", "## Verdict", "", res["verdict"], "", f"Self-test: {'PASS' if res['selftest'] else 'FAIL'}", "", "Nothing filed."]
    (HERE / "STEP4--COOKIE-INVENT.md").write_text("\n".join(md) + "\n")
    for f in ("STEP4--COOKIE-INVENT.json", "STEP4--COOKIE-INVENT.md"):
        (HERE / f).chmod(0o600)
    print(json.dumps({"selftest": res["selftest"], "cases": res["cases"], "packing": [res["packing_mid"], res["packing_with_wall_feed_double"], res["packing_with_wall_feed_and_cooling_double"]]}, indent=1))

if __name__ == "__main__":
    main
