
import csv, os
src = "../t03/"
rows = list(csv.DictReader(open(src + "common/combination-screen.csv")))
priv = list(csv.DictReader(open(src + "private/combination-screen-private.csv")))
notes = {
 "6": "Control layer: routes heat and energy between hosts, lanes and stores; no separate physics gain modeled",
 "7": "Flood, empty and seal enclosures: fluid fill of layers, no storage physics",
 "13": "Liquid cooling fin block: cools the hybrid store enclosure; cooling sized by cell heat, small effect here",
 "16": "GEM: unmeasured properties, not given a number",
 "20": "Chaos cooling paths: jacket and warm loop channels; changes heat pickup by a few percent at most, not modeled separately",
 "21": "Heat-activated split cells: modeled as the high-energy side of the hybrid store",
 "22": "Self-refilling lanes: width switched coolant channels in the hybrid store; cooling only",
 "23": "Tiny BA seed: heat spreading seed, cooling only",
 "77": "Salt cooling: desiccant regeneration from the warm loop; cooling use of leftover heat",
 "100": "HelioMesh: space power source that could charge a store; not a storage physics change",
 "101": "Sun Ring: space power source; same as HelioMesh",
 "102": "Hybrid rocket feed: battery mass for electric pumps, uses the storage figures here",
 "103": "My engine: host whose exhaust can heat split cells",
 "104": "Ground versions of the rocket engine: hosts; earlier test found 4.8 percent of fuel energy in exhaust above 400 C",
 "111": "Hybrid battery and capacitor store: modeled",
 "112": "Meteorite-style interlocking layers: packaging of alternating battery and capacitor cells; geometry only",
 "114": "Steel furnace: hot host, exhaust above 600 C",
 "116": "Super-battery: not tested in this batch",
 "126": "New fuel and power mixes: fuels for a fuel cell stage; not tested in this batch",
 "78": "Waste-to-energy hubs: host with engine exhaust",
 "74": "Steam heating retrofit: warm heat below 400 C, cannot keep split cells conducting",
 "107": "Spacecraft pods: battery pod use; not tested in this batch",
 "110": "Moon and Mars mission plans: use case only",
 "11": "Crystal unit: named as working with split cells; no measured storage property",
 "25": "Tamper protection: required housing, adds small mass",
 "57": "Keyed sensor admission: security, no storage physics",
 "58": "Common control firmware: control only",
 "113": "Coal refinery: possible hot host, not modeled",
 "115": "Mineral refinery: feedstock source for aluminum, not modeled",
 "121": "Oil refinery: possible hot host, not modeled",
}
os.makedirs("common", exist_ok=True); os.makedirs("private", exist_ok=True)
with open("common/combination-screen.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "name", "screened", "reason"])
    for r in rows:
        n = r["n"]
        if n in notes:
            w.writerow([n, r["name"], "in", notes[n]])
        else:
            w.writerow([n, r["name"], "out", "No physical bearing on storage, heat supply to storage, or store cooling in this group"])
with open("private/combination-screen-private.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "name", "screened", "reason"])
    for r in priv:
        n = r["n"]
        if n in ("127", "176"):
            w.writerow([n, r["name"], "in", "Civilian nuclear heat source could host split cells; conceptual only, not modeled"])
        elif n in ("59", "187"):
            w.writerow([n, r["name"], "in", "Syldrun control layer: routing and control only, no storage physics; kept out of commercial figures"])
        elif n == "181":
            w.writerow([n, r["name"], "in", "Helium GEM craft asked for the hybrid store; use case only"])
        elif n == "178":
            w.writerow([n, r["name"], "left out", "Harmful or weapons adjacent; names only"])
        else:
            w.writerow([n, r["name"], "out", "No physical bearing on storage in this group"])
print("done")
