import csv, os, re, json, collections
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(H); B = os.path.dirname(os.path.dirname(D))
A = os.path.join(B, "tests", "all-things")
items = list(csv.DictReader(open(os.path.join(A, "ITEMS.csv"))))
links = list(csv.DictReader(open(os.path.join(A, "LINKS.csv"))))
I = {r["id"]: r for r in items}
def nm(k): return re.sub(r"\s*\(#.*?\)", "", I[k]["name"]).strip if k in I else k
src = collections.defaultdict(list)
for l in links:
    if l["item"] in ("111", "021"): src[(l["item"], l["partner"])].append(l["link_type"]+": "+l["source"][:120])
def S(inv, k): return " | ".join(src.get((inv, k), ["standing lever or all-things screen"]))[:250]

M111 = {
"006": ("partner->hybrid", "look-ahead pre-charging of the fast store"),
"011": ("partner->hybrid", "crystal unit as controller overhead"),
"013": ("partner->hybrid", "fin block cooling of the battery"),
"014": ("partner->hybrid", "HyperID all-in-one as controller overhead"),
"015": ("partner->hybrid", "standalone HyperID as controller overhead"),
"016": ("both", "cells embedded in a GEM power body"),
"020": ("partner->hybrid", "chaos cooling paths on the pack"),
"021": ("both", "split cells as the high-energy side"),
"022": ("partner->hybrid", "self-refilling lanes cooling the pack"),
"023": ("partner->hybrid", "tiny BA seed heat spreader"),
"034": ("hybrid->partner", "local decoupling for the interconnect"),
"041": ("hybrid->partner", "soft-land energy for the floating console"),
"046": ("partner->hybrid", "Syldrun look-ahead and mode selector"),
"057": ("partner->hybrid", "admission latency against pulse length"),
"060": ("hybrid->partner", "spider work unit short range duty"),
"066": ("hybrid->partner", "construction fleet duty"),
"071": ("hybrid->partner", "stationary grid store duty for the campus"),
"074": ("hybrid->partner", "building retrofit pump duty"),
"075": ("hybrid->partner", "water-side retrofit pump duty"),
"076": ("hybrid->partner", "computing rack peak shaving"),
"077": ("partner->hybrid", "salt cooling of the pack and battery heat for regeneration"),
"078": ("hybrid->partner", "waste hub generator buffer"),
"080": ("hybrid->partner", "earth detector node duty"),
"083": ("hybrid->partner", "tube track launch duty"),
"088": ("hybrid->partner", "gyro spin-up duty"),
"090": ("hybrid->partner", "ship propulsion and gyro spin-up"),
"091": ("hybrid->partner", "sea-salt device duty"),
"092": ("hybrid->partner", "ship propulsion duty"),
"102": ("hybrid->partner", "rocket feed pump start"),
"103": ("both", "engine electric start and engine heat warming the pod"),
"104": ("hybrid->partner", "ground engine start and buffer"),
"106": ("hybrid->partner", "nozzle skirt actuator"),
"110": ("partner->hybrid", "battery pod warmed by engine heat"),
"112": ("partner->hybrid", "hex layers and bus length"),
"113": ("hybrid->partner", "coal refinery buffer mass and cost"),
"114": ("hybrid->partner", "steel furnace induction buffer"),
"116": ("both", "aluminum-sulfur stage as high-energy side"),
"118": ("hybrid->partner", "vehicle regen duty and mass effect"),
"120": ("hybrid->partner", "swell recapture duty"),
"123": ("hybrid->partner", "local capacitor mesh"),
"126": ("both", "buffer beside a steady fuel cell"),
"134": ("hybrid->partner", "night store duty"),
}
O111 = {
"002": ("hybrid->partner", "the cone intake brings power into a package; a local fast store at the intake could smooth draw"),
"004": ("hybrid->partner", "rack-edge storage space could hold the store"),
"005": ("partner->hybrid", "rack frame material regions could house cells"),
"007": ("partner->hybrid", "sealed enclosures could protect a stationary store"),
"010": ("partner->hybrid", "super cable resistance would change bus losses"),
"025": ("partner->hybrid", "potted core protection for the controller"),
"026": ("partner->hybrid", "AI vision could forecast upcoming load pulses"),
"027": ("hybrid->partner", "tensor engine power jumps as a load"),
"032": ("hybrid->partner", "power jumps in the scaling design as a load"),
"033": ("partner->hybrid", "roots and veins could route coolant through the pack"),
"039": ("hybrid->partner", "hex game console power draw"),
"042": ("hybrid->partner", "levitation core power draw"),
"043": ("partner->hybrid", "probe stack timing for state of charge sensing"),
"052": ("partner->hybrid", "four-way sensing of pack state"),
"058": ("partner->hybrid", "safety firmware for the selector"),
"061": ("hybrid->partner", "giant spider carrier power"),
"062": ("hybrid->partner", "space spider power"),
"063": ("hybrid->partner", "spider add-on tools as pulsed loads"),
"064": ("hybrid->partner", "space robot power"),
"065": ("hybrid->partner", "grappler arm and spin ring pulses"),
"068": ("hybrid->partner", "tow and service vehicle battery"),
"070": ("partner->hybrid", "lightweight hull as pack enclosure"),
"072": ("hybrid->partner", "Sunreach power storage"),
"079": ("hybrid->partner", "pipe protection sensors and valves need backup power"),
"082": ("hybrid->partner", "crater-sea city stationary storage"),
"086": ("hybrid->partner", "civilian twins power storage"),
"087": ("hybrid->partner", "hazmat set and water reserve backup power"),
"089": ("hybrid->partner", "wave counter actuation"),
"094": ("partner->hybrid", "cargo hull as a rarely moved store carrier"),
"095": ("partner->hybrid", "vibration mount for vehicle packs"),
"096": ("hybrid->partner", "tsunami stopper power"),
"097": ("hybrid->partner", "hurricane stopper power"),
"098": ("hybrid->partner", "see-through relay power"),
"099": ("hybrid->partner", "gravity mover power"),
"100": ("hybrid->partner", "HelioMesh storage"),
"101": ("hybrid->partner", "Sun Ring power storage"),
"105": ("hybrid->partner", "catcher actuation pulses"),
"107": ("hybrid->partner", "spacecraft pod power"),
"108": ("hybrid->partner", "drop pod power"),
"109": ("hybrid->partner", "space waste routing power"),
"115": ("hybrid->partner", "mineral refinery buffer"),
"117": ("hybrid->partner", "wheel hub motor pulses"),
"121": ("hybrid->partner", "oil refinery electric buffer"),
"122": ("partner->hybrid", "ceramic panels as thermal barrier in the pack"),
"124": ("partner->hybrid", "radiation shielding for space packs"),
"125": ("partner->hybrid", "the new mats as electrodes or separators"),
"128": ("hybrid->partner", "interactive holo power"),
"130": ("hybrid->partner", "robot medical scan power"),
"132": ("hybrid->partner", "body armor electronics power"),
"133": ("hybrid->partner", "home oxygen kit backup power"),
"135": ("hybrid->partner", "synthetic brain power"),
"141": ("partner->hybrid", "ten small improvements applied to the store"),
"142": ("partner->hybrid", "device add-on catalog features"),
"143": ("partner->hybrid", "building and vehicle add-on catalog features"),
"144": ("partner->hybrid", "short idea lists applied to the store"),
"145": ("partner->hybrid", "old-TV mechanisms and cross-cutting ideas"),
"N4": ("hybrid->partner", "quantum chain link power"),
"001": ("hybrid->partner", "HoldGate link power bursts"), "008": ("hybrid->partner", "optical core power"), "012": ("hybrid->partner", "memory stick backup power"),
"017": ("hybrid->partner", "crystal hyperlink power"), "018": ("partner->hybrid", "LightGate heat handling"), "019": ("hybrid->partner", "air-gap computer power"),
"024": ("hybrid->partner", "four-mode computing power"), "030": ("hybrid->partner", "X-hub power"), "035": ("hybrid->partner", "quantum computer ride-through power"),
"036": ("hybrid->partner", "trapped-ion computer ride-through power"), "037": ("hybrid->partner", "photonic quantum computer ride-through power"),
"038": ("hybrid->partner", "qubit device power"), "040": ("hybrid->partner", "display power"), "047": ("hybrid->partner", "Cuda replacement rack power"),
"048": ("hybrid->partner", "hybrid GPU runtime power"), "053": ("hybrid->partner", "sealed backup container power"), "055": ("hybrid->partner", "security hardware backup power"),
"069": ("partner->hybrid", "ice module as pack cooling sink"), "073": ("hybrid->partner", "Swiftforge computing power"), "081": ("hybrid->partner", "hex capsule dome storage"),
"085": ("hybrid->partner", "water tunnel pumping power"), "093": ("hybrid->partner", "underwater barge tunnel power"), "119": ("partner->hybrid", "basalt rebar for stationary store housing"),
"129": ("hybrid->partner", "Elder Freedom device power"), "131": ("hybrid->partner", "anatomy sensing power"), "136": ("hybrid->partner", "farm power storage"),
"LEVER-MATS": ("partner->hybrid", "the materials for cells and packaging"),
}
M111["LEVER-REUSE"] = ("both", "regenerative capture and battery heat reuse")
M021 = {
"001": ("partner->split", "HoldGate link heat as a low temperature source"),
"006": ("partner->split", "control layer charging timing"),
"011": ("partner->split", "crystal unit rack heat"),
"012": ("partner->split", "memory stick heat"),
"013": ("partner->split", "fin block outlet heat"),
"014": ("partner->split", "HyperID all-in-one rack heat"),
"015": ("partner->split", "standalone HyperID rack heat"),
"016": ("partner->split", "GEM rack heat"),
"019": ("partner->split", "air-gap computer heat"),
"020": ("partner->split", "chaos channels on the warm loop"),
"022": ("partner->split", "self-refilling lanes outlet heat"),
"023": ("partner->split", "tiny BA seed spreader lowering jacket drop"),
"033": ("partner->split", "tree-vein channels on the warm loop"),
"046": ("partner->split", "Syldrun charging timing"),
"047": ("partner->split", "Cuda replacement rack heat"),
"060": ("partner->split", "spider factory fuel cell and turbine hybrid exhaust"),
"061": ("partner->split", "giant spider carrier engine exhaust"),
"066": ("partner->split", "construction fleet engine exhaust"),
"071": ("partner->split", "computing campus generator exhaust"),
"074": ("partner->split", "steam-heating retrofit heat"),
"075": ("partner->split", "water-side retrofit heat"),
"076": ("partner->split", "Dataplex hall heat"),
"077": ("both", "salt-liquid loop on leftover exhaust heat"),
"078": ("partner->split", "waste hub engine exhaust"),
"082": ("partner->split", "crater-sea city geothermal heat"),
"090": ("partner->split", "ship engine exhaust"),
"092": ("partner->split", "ship engine exhaust"),
"094": ("partner->split", "cargo ship engine exhaust"),
"103": ("partner->split", "the engine exhaust"),
"104": ("partner->split", "ground engine exhaust"),
"111": ("both", "fast buffer beside the split cells"),
"112": ("partner->split", "meteorite layer skin heat"),
"113": ("partner->split", "coal refinery sub-furnace heat"),
"114": ("partner->split", "steel furnace off-gas"),
"115": ("partner->split", "mineral refinery furnace heat"),
"116": ("both", "super-battery fuel cell stage and aluminum-sulfur bay"),
"118": ("partner->split", "car exhaust"),
"120": ("partner->split", "transformer heat"),
"121": ("partner->split", "oil refinery heater flue"),
"122": ("both", "ceramic kiln heat and ceramic insulation"),
"125": ("partner->split", "the mats for ion steering, insulation and heat storage"),
"126": ("partner->split", "fuel mix solid oxide fuel cell exhaust"),
"LEVER-REUSE": ("both", "heat-store hold and cascade reuse"),
"LEVER-MATS": ("partner->split", "the materials for ion steering"),
}
O021 = {
"002": ("partner->split", "cone intake heat as a rack source"),
"005": ("partner->split", "rack frame material regions for mounting"),
"007": ("partner->split", "sealed enclosures for the stack"),
"008": ("partner->split", "optical core heat"),
"010": ("partner->split", "super cable for stack current collection"),
"017": ("partner->split", "crystal hyperlink heat"),
"018": ("partner->split", "LightGate heat and light steering of ions"),
"024": ("partner->split", "four-mode computing heat"),
"027": ("partner->split", "tensor engine heat"),
"030": ("partner->split", "X-hub heat"),
"034": ("partner->split", "interconnect heat"),
"035": ("partner->split", "4 K quantum computer waste heat from its cryocooler"),
"036": ("partner->split", "trapped-ion principles for ion steering"),
"037": ("partner->split", "photonic quantum computer heat"),
"038": ("partner->split", "trapped-ion devices for ion steering"),
"039": ("partner->split", "console heat"),
"048": ("partner->split", "hybrid GPU runtime heat"),
"052": ("partner->split", "four-way sensing of stack state"),
"058": ("partner->split", "safety firmware for hot stack"),
"062": ("partner->split", "space spider heat"),
"063": ("partner->split", "spider add-on heat"),
"064": ("partner->split", "space robot heat"),
"067": ("split->partner", "stored heat for curing concrete"),
"068": ("partner->split", "service vehicle heat"),
"069": ("split->partner", "ice module as cold sink"),
"072": ("partner->split", "Sunreach heat"),
"073": ("partner->split", "Swiftforge computing heat"),
"079": ("partner->split", "pipe protection for exhaust and salt loops"),
"083": ("partner->split", "tube track heat"),
"086": ("partner->split", "civilian twins heat"),
"087": ("partner->split", "hazmat handling for hot salts"),
"088": ("partner->split", "gyro heat"),
"091": ("both", "sea-salt device as salt source and heat user"),
"093": ("split->partner", "stored power for the underwater barge tunnel"),
"095": ("partner->split", "vibration mount for vehicle stacks"),
"097": ("partner->split", "hurricane stopper heat"),
"098": ("partner->split", "see-through relay heat"),
"100": ("partner->split", "HelioMesh heat"),
"102": ("partner->split", "rocket feed preburner heat during short burns"),
"106": ("partner->split", "nozzle and reentry skirt heat during short burns"),
"107": ("partner->split", "spacecraft pod heat"),
"109": ("split->partner", "space waste routing heat reuse"),
"110": ("partner->split", "mission battery pod warming"),
"119": ("partner->split", "basalt as stack structure"),
"123": ("partner->split", "ceramic-hex sandwich as insulation"),
"124": ("partner->split", "radiation shielding around the stack"),
"130": ("partner->split", "medical scan heat"),
"133": ("both", "oxygen handling shared with home oxygen kits"),
"134": ("partner->split", "solar heat"),
"135": ("partner->split", "synthetic brain heat"),
"136": ("split->partner", "stored heat for farms"),
"141": ("partner->split", "ten small improvements applied to the stack"),
"142": ("partner->split", "device add-on catalog features"),
"143": ("partner->split", "building and vehicle add-on catalog features"),
"144": ("partner->split", "short idea lists applied to the stack"),
"145": ("partner->split", "old-TV mechanisms and cross-cutting ideas"),
"N4": ("partner->split", "quantum chain link heat"),
"004": ("partner->split", "rack-edge storage space for a stack"), "025": ("partner->split", "potted core heat"), "026": ("partner->split", "AI vision computing heat"),
"032": ("partner->split", "power jump heat"), "041": ("partner->split", "floating console heat"), "042": ("partner->split", "levitation core heat"),
"043": ("partner->split", "probe stack sensing of stack state"), "057": ("partner->split", "keyed admission of stack sensors"), "070": ("partner->split", "lightweight hull around a vehicle stack"),
"081": ("split->partner", "stored heat for hex capsule domes"), "085": ("split->partner", "stored power for water tunnels"), "096": ("split->partner", "stored power for the tsunami stopper"),
"099": ("split->partner", "stored power for gravity movers"), "101": ("partner->split", "Sun Ring heat"), "105": ("split->partner", "stored power for the catcher"),
"108": ("partner->split", "drop pod reentry heat"), "128": ("partner->split", "interactive holo heat"), "132": ("split->partner", "stored power for body armor"),
}
LEV = {"LEVER-REUSE": "Recapture and reuse loops", "LEVER-MATS": "The materials"}
def name(k): return LEV.get(k) or nm(k)

def outr(inv, k):
    n = nm(k); sup = I[k]["supplies"] or "no listed supply"
    if inv == "111": return f"{n} supplies {sup}; no pulsed electrical load or storage part that the hybrid store would serve"
    return f"{n} supplies {sup}; no heat source above ambient or stack part for the split cells"

rows = []; owed = []; done = []
pub = [r["id"] for r in items if r["kind"] in ("dossier", "candidate") and r["private"] != "yes" and r["weapon_excluded"] == "no"]
for k in pub + list(LEV):
    row = [k, name(k)]
    for inv, M, O in (("111", M111, O111), ("021", M021, O021)):
        if k == inv: row.append("n/a"); continue
        if k in M: row.append("in: modeled, "+M[k][1])
        elif k in O:
            row.append("in: owed, "+O[k][1]); owed.append([nm(inv), name(k), O[k][0], O[k][1], S(inv, k)])
        else: row.append("out: "+outr(inv, k))
    rows.append(row)
with open(os.path.join(D, "combination-screen.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "title", "for_111", "for_021"]); w.writerows(rows)
with open(os.path.join(D, "COMBOS-OWED.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["invention", "partner", "direction", "why_relevant", "source"]); w.writerows(owed)
for r in csv.DictReader(open(os.path.join(A, "COMBOS-OWED.csv"))):
    for inv, M in (("111", M111), ("021", M021)):
        other = r["invention"] if r["partner"] == inv else (r["partner"] if r["invention"] == inv else None)
        if other and other in M:
            done.append([r["batch"], nm(r["invention"]), nm(r["partner"]), M[other][1]])
        elif other: print("NOT DONE", r["batch"], inv, other)
with open(os.path.join(D, "COMBOS-DONE.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["earlier_batch", "invention", "partner", "modeled_as"]); w.writerows(done)

# private
P111 = {"059": "sealed Syldrun layers in the control layer", "127": "civilian nuclear plant as a steady source needing a buffer",
 "137": "power platforms needing a buffer", "139": "heat-signature skins around a warm pack", "140": "military spider power",
 "150": "new media family 5 as a cell material", "157": "Media B as a cell material", "181": "helium GEM craft power points",
 "176": "fusion mini sun as a source needing a buffer", "171": "superconductor bus", "172": "low-cost conductor bus", "182": "heat floor around the pack"}
P021 = {"059": "sealed Syldrun layers in the control layer", "127": "civilian nuclear heat as a host", "137": "power platform heat",
 "139": "heat-signature skins around the stack", "140": "military spider heat", "169": "coated channels for the warm loop",
 "176": "fusion mini sun heat", "182": "heat floor as a source", "165": "boron-seeded BAs spreader", "167": "better boron spreader",
 "168": "diamond-replacement films as spreader", "172": "low-cost conductors for current collection", "161": "stretch-bond mat for ion steering"}
for k in [r["id"] for r in items if r["kind"] == "dossier" and r["private"] == "yes" and r["supplies"] == "material"]:
    P021.setdefault(k, nm(k)+" for ion steering or insulation")
prow = []; powed = []
for r in items:
    if r["kind"] != "dossier" or r["private"] != "yes" or r["weapon_excluded"] != "no": continue
    k = r["id"]; row = [k, nm(k)]
    for inv, P in (("111", P111), ("021", P021)):
        if k in P:
            row.append("in: owed, "+P[k]); powed.append([nm(inv), nm(k), "partner->"+("hybrid" if inv == "111" else "split"), P[k], S(inv, k)])
        else: row.append("out: "+outr(inv, k))
    prow.append(row)
with open(os.path.join(D, "private", "combination-screen-private.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "title", "for_111", "for_021"]); w.writerows(prow)
with open(os.path.join(D, "private", "COMBOS-OWED-private.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["invention", "partner", "direction", "why_relevant", "source"]); w.writerows(powed)

# catalog and knobs
MOD = {"HHYBCAP1": "hybrid.py", "HHYBCAP-PAIR1": "hybrid.py active", "HHYBCAP-BLEND1": "hybrid.py fast_alone", "HPICKSC2": "combos.json pocket_buffer",
 "HAMMAT1": "combos.json ion_steering", "HHARV1": "results.json chip and filed", "HHEATCOOL1": "combos.json scale", "HHEATGATE1": "system.py",
 "HIONGATE1": "combos.json ion_steering", "HSTORE1": "system.py day", "HQUBITSELFFEED1": "combos.json rack_heat", "PICK--ALLMATS": "combos.json ion_steering",
 "HC2C1": "combos.json rack_heat", "HGPUFMTNET1": "combos.json rack_heat", "HGPURACKREDUCE1": "combos.json rack_heat", "HGPUSUPERPATH1": "combos.json rack_heat",
 "HBATDENSE1": "combos.json super_battery", "HRECAP1": "combos.json regen", "H453ALLTRACKS23": "results.json steel furnace"}
kw = re.compile(r"recaptur|energy|power buffer|batter|capacitor|supercap|split.?cell|thermoelectric|fuel cell|waste heat|excess heat|heat store|energy stor", re.I)
H111K = {"HHYBCAP1", "HHYBCAP-PAIR1", "HHYBCAP-BLEND1", "HPICKSC2", "HBATDENSE1", "HRECAP1", "H453ALLTRACKS23"}
rel = {"111": re.compile(r"power|electr|cool|store|storage|buffer|pulse|load|motor|drive|charge|current|cell|control|sens", re.I), "021": re.compile(r"heat|thermal|hot|exhaust|cool|ion|ceramic|\bmats?\b|material|insul|salt|fuel|power|store|engine|furnace", re.I)}
for priv, path in ((False, os.path.join(D, "catalog-and-knob-review.csv")), (True, os.path.join(D, "private", "catalog-and-knob-review-private.csv"))):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "name", "kind", "parent", "for_111", "for_021"])
        for r in items:
            if r["kind"] in ("dossier", "candidate") or r["weapon_excluded"] != "no": continue
            if (r["private"] == "yes") != priv: continue
            par = r["mapped_dossier"] or r["parent"]
            nmx = re.sub(r"(JX-)?PPA-?[\w-]*", "filing", r["name"][:100], flags=re.I).replace("\u2014", ",").replace("\u2013", "-")
            out = [r["id"], nmx, r["kind"], par]
            for inv, M, O in (("111", M111, O111), ("021", M021, O021)):
                if r["id"] in MOD and ((r["id"] in H111K) == (inv == "111")): out.append("in: modeled, "+MOD[r["id"]])
                elif par == inv: out.append("in: owed, part of this invention")
                elif r["kind"] == "material": out.append("in: owed, the material for "+("cells or packaging" if inv == "111" else "ion steering, insulation or heat storage"))
                elif kw.search(r["name"]): out.append("in: owed, storage or heat reuse idea")
                elif (par in M or par in O) and rel[inv].search(r["name"]): out.append("in: owed, relevant detail of "+nm(par))
                else: out.append("out: "+r["id"]+" ("+(nm(par) if par in I else "unmapped")+") names no "+("storage or power load" if inv == "111" else "heat source or stack material"))
            w.writerow(out)
LATER = [
("B10_CER_HEX", "ceramic hex tiles on braided carrier", "bundle-10", "in: owed, ceramic tiles as pack barrier", "in: modeled, combos.json insul"),
("B10_SOFTLAND", "supercapacitor bank for floating console soft-land", "bundle-10", "in: modeled, more_partners.json", "out: soft-land bank has no heat source"),
("B10_HYB_OPT_SI", "hybrid optical silicon compute", "bundle-10", "in: owed, compute power load", "in: modeled, combos.json rack_heat"),
("B11_ROCKET", "rocket nozzle and reentry skirt with the battery tech", "bundle-11", "in: modeled, more_partners.json", "in: owed, short burn heat"),
("B11_PODS", "landing pods and battery pod", "bundle-11", "in: modeled, more_partners.json engine heat warming the pod", "in: modeled, combos.json als_bay"),
("B09_MATS", "ceramic mats and phase-change media for fuel cell hot bay", "bundle-09", "in: owed, ceramic mats as pack barrier", "in: modeled, combos.json insul and pcm"),
("B07_SWELL", "swell recapture into capacitor and aluminum-sulfur", "bundle-07", "in: modeled, results.json Hexformer", "in: modeled, combos.json als_bay"),
("CHS_MESH", "local capacitor mesh in ceramic-hex sandwich", "ceramic-hex-sandwich", "in: modeled, more_partners.json", "in: owed, sandwich insulation"),
("H453_STORE", "hybrid store buffering steel furnace", "steel furnace Step 4", "in: modeled, results.json steel furnace", "in: modeled, results.json the steel furnace off-gas"),
]
with open(os.path.join(D, "catalog-and-knob-review.csv"), "a", newline="") as f:
    w = csv.writer(f)
    for i, n, p, a, b in LATER: w.writerow([i, n, "later knob", p, a, b])
print("modeled", len(M111), len(M021), "owed", len(O111), len(O021), "private owed", len(P111), len(P021), "done", len(done))
