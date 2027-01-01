"""Combination screen over the full day-one set (dossiers/ and private/). Groups by keyword; marks items screened in."""
import os, csv, glob, re
base = "/workspace/legal/day-one-rebuild-2026-12-29/"
items = []
for folder in ["dossiers", "private"]:
    for p in sorted(glob.glob(base + folder + "/*.md")):
        title = open(p, errors="ignore").readline().strip("# \n")
        items.append((folder, os.path.basename(p), title))

groups = [
 ("computing and interconnect", r"^(00[1-9]|01[0-9]|02[0-9]|03[0-8]|04[3-9]|05[0-8])"),
 ("consoles, displays, holo", r"^(039|040|041|128)"),
 ("spiders, robots, fleet", r"^(06[0-6]|140)"),
 ("buildings, cities, water, sea", r"^(06[7-9]|07[0-9]|08[0-9]|09[0-9])"),
 ("space and mission", r"^(10[0-9]|11[0]|187)"),
 ("materials and structures", r"^(11[2-9]|12[0-5])"),
 ("energy, fuel, batteries, engines", r"^(10[2-4]|11[1]|116|126|02[1]|023|016)"),
 ("private making and science", r"^(14[6-9]|15[0-9]|16[0-9]|17[0-9]|18[0-7])"),
]
IN = {
 "126": {"013": "cooling of fuel cells and packs: reuse t01-review fin block figures",
         "021": "split cells recover exhaust heat of generators: heat reuse",
         "111": "battery and capacitor buffer for pulses",
         "116": "Super-battery cascade is a later form of the fuel mix",
         "078": "waste-to-energy and chaos mixing feed waste fuel",
         "102": "hybrid feed: electric drive share",
         "103": "engine efficiency sets fuel use of carriers",
         "104": "ground versions: heat reuse",
         "112": "interlocking layers hold battery cells in walls",
         "020": "chaos mixing for fuel",
         "077": "salt cooling",
         "006": "control layer routes between sources",
         "046": "Syldrun control layer"},
 "112": {"111": "battery and capacitor cells in the layers",
         "094": "cargo hull flood compartments",
         "103": "engine frame and housings",
         "123": "ceramic hex sandwich panel: competing sandwich",
         "122": "ceramic panels",
         "119": "basalt rebar",
         "125": "new mats used elsewhere",
         "016": "GEM gel fill",
         "021": "split cells",
         "077": "salt liquid fill",
         "006": "control layer"},
 "023": {"013": "cold plate sink: t01-review resistance",
         "020": "chaos cooling paths",
         "022": "self-refilling lanes",
         "021": "split cells as heat reuse converter",
         "016": "GEM gel",
         "019": "air-gap computer",
         "033": "roots and veins: tree-vein feed",
         "125": "new mats",
         "168": "diamond replacement films",
         "164": "BAs growth chamber (making, private)",
         "165": "boron-seeded BAs (making, private)"},
}
rows = []
for folder, fn, title in items:
    num = fn[:3]
    grp = "other"
    for g, pat in groups:
        if re.match(pat, num): grp = g; break
    row = dict(n=num, title=title, folder=folder, group=grp)
    for tgt in ["126", "112", "023"]:
        if num == tgt:
            row["for_" + tgt] = "self"
        elif num in IN[tgt]:
            row["for_" + tgt] = "in: " + IN[tgt][num]
        else:
            row["for_" + tgt] = "out: no physical path to this system's heat, energy, mass or joint load"
    rows.append(row)
with open("combination-screen.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
print(len(rows))
for tgt in ["126", "112", "023"]:
    print(tgt, sum(1 for r in rows if r["for_" + tgt].startswith("in")))
