import csv, glob, os
base = "/workspace/legal/day-one-rebuild-2026-12-29"
items = []
for d in ("dossiers", "private"):
    for p in sorted(glob.glob(f"{base}/{d}/*.md")):
        n = os.path.basename(p)[:-3]
        if n.startswith("PENDING"): continue
        items.append((n, d == "private"))
items += [("N1 Bible and religious-text movie app", False), ("N4 Quantum chain link", False), ("N6 Floating droplet data toy", False)]

compute = "Computing hardware part (processor, memory, interconnect, cooling or console). It moves data or heat inside electronics and has no stream into crude separation, and the refinery sends it no feed."
security = "Security or storage-control part for computing. It guards data and devices; it does not change heat, separation, power supply or byproduct recovery in the refinery, and the refinery is not a computing host for it."
quantum = "Quantum computing part. No crude, heat or power stream connects it to the refinery in either direction."
space = "Space launch, spacecraft or orbital item. It neither supplies nor uses refinery streams; refinery fuels are ordinary products sold to many users."
ship = "Ship, hull or sea structure. It does not feed or heat the refinery; crude transport by ship is outside the refinery boundary and the same for every version."
building = "Building comfort, city or water-network item. Its heat and water loops serve occupied buildings, not a crude unit, and the refinery does not supply it except as ordinary fuel sales."
medical = "Body, medical, food or consumer item. No material or energy stream links it with crude refining."
making = "Private making method for crystals, films or conductors. It could matter only as a future source of mesh or wall material, with no stated refinery use and no measured property to model."
media = "Private media or content family. It has no physical stream to or from the refinery."

S = {}  # id prefix -> (to_refinery, from_refinery, status, reason, owed_why)
def put(prefix, a, b, st, r, owed=""):
    S[prefix] = (a, b, st, r, owed)

for k in ["001","002","003","004","005","008","009","010","011","012","013","017","020","022","023","024","026","027","028","029","030","031","032","033","034","039","040","041","042","047","048"]:
    put(k, "none", "none", "out", compute)
for k in ["007","019","025","049","050","051","052","053","054","055","056","057","058","059"]:
    put(k, "none", "none", "out", security)
for k in ["035","036","037","038","N4"]:
    put(k, "none", "none", "out", quantum)
for k in ["062","064","068","102","103","105","106","107","108","109","110","187"]:
    put(k, "none", "none", "out", space)
for k in ["088","089","090","092","093","094","095"]:
    put(k, "none", "none", "out", ship)
for k in ["069","074","075","076","081","082","083","084","085","096","097"]:
    put(k, "none", "none", "out", building)
for k in ["129","130","131","132","133","134","135","136"]:
    put(k, "none", "none", "out", medical)
for k in ["158","159","160","161","162","163","164","165","166","167","168","169","170","171","172","175"]:
    put(k, "possible material source", "none", "owed", making, "Check whether the mesh, rod or chamber materials come from this method; no property data yet.")
for k in ["146","147","148","149","150","151","152","153","154","155","156","157"]:
    put(k, "none", "none", "out", media)

put("006", "control", "none", "owed", "Syldrun control layer, a standing lever. requested to put the refinery in Syldrun (). Control can time heat, vacuum and naphtha flows but cannot beat the heat balance.", "Model Syldrun scheduling of stage heat, vacuum and naphtha dosing.")
put("014", "none", "none", "out", "HyperID gel computing all-in-one. Considered as the HyperID lever: it is a computing substrate, and nothing in the refinery designs uses HyperID material or data tagging.")
put("015", "none", "none", "out", "HyperID standalone. Considered as the HyperID lever: an identity and data substance, with no stated role in crude separation, heating or byproduct recovery.")
put("016", "possible heat or power medium", "none", "owed", "GEM gel carries HyperID substance. Its heat conduction was tested in t04, but no refinery use is stated; it could only serve as a heat-transfer or storage medium.", "Check GEM as heat-transfer medium or store for refinery waste heat; needs GEM property data.")
put("018", "none", "none", "out", "LightGate optical switching. It routes light signals in computing and has no crude, heat or power stream with the refinery.")
put("021", "heat to power", "waste heat source", "owed", "Heat-activated split cells turn heat into power and could use FCC or overhead heat, in place of the steam export credited here.", "Model split cells on FCC regenerator and overhead heat against steam export.")
put("043", "none", "none", "out", "Probe stack and timing for sensing or imaging. No stated use on crude streams; online analyzers are standard instruments.")
put("044", "none", "none", "out", "Two-note trumpet, a musical instrument. No stream connects it to the refinery.")
put("045", "none", "none", "out", "Prism face spacer, an optical spacing part. No stream connects it to the refinery.")
put("046", "none", "none", "out", "Syldrun containment and switchoff for computing safety. The refinery control role is screened under the control layer (006).")
put("060", "construction", "none", "out", "Spider factory builds structures. It could erect a refinery but does not change the process energy or yield tested here.")
put("061", "transport", "none", "out", "Giant spider carrier moves cargo. Transport is outside the refinery boundary and the same for all versions.")
put("063", "none", "none", "out", "Spider add-ons for the spider family. No refinery process role is stated.")
put("065", "none", "none", "out", "Grappler arms and spin ring for handling or docking. No refinery process role is stated.")
put("066", "construction", "none", "out", "Construction fleet builds sites. It could build the plant but does not change separation energy or yield.")
put("067", "construction material", "petcoke or ash use", "owed", "Faster concrete and spray forms could use refinery solids or build buried pipe trenches.", "Check whether refinery coke or ash feeds the concrete, and burial construction cost.")
put("070", "none", "none", "out", "Lightweight hull. No stream connects a hull to the refinery process.")
put("071", "none", "none", "out", "Wellspring water module for habitats. Refinery water reuse is already a closed loop in the design; no added stream is stated.")
put("072", "solar heat or power", "none", "owed", "Sunreach solar collector could supply low-grade heat or power to the electric mesh design.", "Model solar heat or power supply to the all-electric pipe.")
put("073", "none", "none", "out", "Swiftforge fabrication module. It could make parts but does not change the process tested.")
put("077", "cooling or drying", "waste heat", "owed", "Salt-liquid dryer uses waste heat to dry air; refinery overhead heat could recharge it, and it is named with the coal refinery.", "Model refinery waste heat recharging the salt-liquid dryer as a byproduct credit.")
put("078", "none", "residue or coke feed", "owed", "Waste-to-energy hubs could take coke or residues when operators sell coke instead of upgrading it ().", "Model coke sale or waste-hub use against on-site finishing.")
put("079", "pipe protection", "none", "owed", "Pipe protection could protect the buried charged-mesh pipe and crude line.", "Check pipe protection on the buried pipe option.")
put("080", "none", "none", "out", "Earth detector network senses ground conditions. It does not change refinery energy or yield.")
put("086", "none", "none", "out", "Civilian twins, flying helpers and remote kits. No refinery process role is stated.")
put("087", "containment", "none", "owed", "Hazmat handling set could serve spill and sour-gas handling around the refinery.", "Check hazmat handling for sour water and H2S streams.")
put("091", "brine pre-strip", "salts", "owed", "The seawater brine tech is the front-end crude pre-stripper named () and on the Works with line. Standard desalters already remove salt, so the gain is extra salt, metal recovery and corrosion avoided.", "Model brine pre-strip against a standard desalter, with salt and metal value.")
put("098", "none", "none", "out", "See-through relay passes signals or views through walls. No refinery stream.")
put("099", "none", "none", "out", "Gravity movers for lifting or propulsion. No refinery process role is stated.")
put("100", "power", "none", "owed", "HelioMesh solar power could feed the all-electric charged-mesh pipe, whose result depends on cheap electricity.", "Model HelioMesh power cost for the all-electric pipe.")
put("101", "power", "none", "owed", "Sun Ring space solar power. Same question as HelioMesh for the electric pipe, at unproven cost.", "Model Sun Ring power cost for the all-electric pipe.")
put("104", "heat and power", "fuel gas", "owed", "Ground versions of the engine make heat and power and could burn refinery fuel gas for the electric design.", "Model ground engine unit burning fuel gas for mesh power and heat.")
put("111", "power storage", "surplus power", "owed", "Hybrid battery and capacitor store could hold surplus power the owner planned to store or sell ().", "Model storage of surplus FCC and fuel-gas power.")
put("112", "vessel structure", "none", "out", "Meteorite-style interlocking layers are a structural joint. They could join vessels but do not change separation energy or yield.")
put("113", "shared furnace and stack heat", "shared byproducts", "owed", "Coal refinery shares the furnace and stack concept the owner started from (, ) and names the oil refinery.", "Model shared furnace and stack heat between coal and oil refineries.")
put("114", "furnace heat and retrofit", "none", "owed", "Steel furnace is the furnace and retrofit work on the Works with line; furnace heat routing came from it.", "Model the furnace heat recovery on the sawtooth base.")
put("115", "byproduct processing", "metals and acid", "owed", "Mineral refinery could process vanadium, nickel and catalyst metals recovered from residues, using recovered acid.", "Model metal recovery value through the mineral refinery.")
put("116", "power storage", "surplus power", "owed", "Super-battery could store surplus power for the electric design or sale.", "Model super-battery storage of surplus power.")
put("117", "none", "none", "out", "Hex-lock wheel and quick-click hub are mechanical connectors. No refinery process role.")
put("118", "none", "fuel product", "out", "200 MPGe car shaping uses fuel or power in a vehicle. Fuel economy is outside the refinery boundary.")
put("119", "construction", "none", "out", "Basalt rebar reinforces concrete. It does not change refinery energy or yield.")
put("120", "staged retrofit", "none", "owed", "Hexformer is named for staged retrofit on the Works with line; the owner compared the refinery retrofit to the transformer ().", "Model staged retrofit built alongside a running plant.")
put("121", "self", "self", "self", "The oil refinery itself.")
put("122", "lining or insulation", "none", "owed", "Ceramic panels, the new mat, are part of the later materials work on the Works with line; could line or insulate hot chambers.", "Check ceramic panel lining and insulation effect on heat loss.")
put("123", "lining or insulation", "none", "owed", "Ceramic hex sandwich panel could insulate chambers or the buried pipe.", "Check sandwich panel insulation on heat loss.")
put("124", "none", "La/Ce from spent catalyst", "owed", "Radiation shielding names oil refinery byproducts as a source of La/Ce from spent FCC catalyst.", "Model spent-catalyst La/Ce recovery value for shielding.")
put("125", "materials", "byproduct feed", "owed", "New mats used elsewhere, later materials work on the Works with line; petcoke and boron were raised ().", "Check refinery byproducts as feed for the new materials.")
put("126", "power supply", "fuel gas", "owed", "New fuel and power mixes could power the electric mesh design; t06 gives fuel cell and generator figures.", "Model fuel-gas fuel cell power for the electric pipe.")
put("127", "heat and power", "none", "owed", "Civilian nuclear containment could supply low-carbon heat and power to the electric design.", "Model nuclear heat and power supply to the electric pipe.")
put("128", "none", "none", "out", "Interactive holo display. No refinery process stream.")
put("137", "site protection", "none", "out", "Protective vessel and field fortification protects sites. It does not change process energy or yield.")
put("138", "none", "none", "out", "Civilian antimatter confinement is a containment concept with no refinery stream.")
put("139", "none", "none", "out", "Signature-management skins change heat signatures. Not a refinery process function.")
put("140", "none", "none", "out", "Military spider platform. No civilian refinery process role.")
put("141", "possible", "possible", "owed", "Ten small improvements catalog; checked for refinery, heat or oil items.", "Screen catalog entries one by one for refinery use.")
put("142", "possible", "possible", "owed", "Device add-on catalog; keyword hits were cooling oil, not crude, but entries were not screened one by one.", "Screen catalog entries one by one for refinery use.")
put("143", "possible", "possible", "owed", "Building and vehicle add-on catalog; keyword hits were cooling oil and vehicle oil changes.", "Screen catalog entries one by one for refinery use.")
put("144", "possible", "possible", "owed", "Short idea lists; not screened entry by entry in this run.", "Screen short idea lists for refinery use.")
put("145", "possible", "possible", "owed", "Old TV mechanisms and cross-cutting ideas; keyword hits were oil cooling for electronics.", "Screen cross-cutting ideas for refinery use.")
put("173", "none", "none", "out", "Contract-factory strategy is a business plan for making parts, not a process input.")
put("174", "none", "none", "out", "Mobius maps are optical or mapping layouts. No refinery stream.")
put("176", "heat and power", "none", "owed", "Fusion mini sun could supply heat and power to the electric design, at unproven cost.", "Model fusion heat and power supply if figures exist.")
put("177", "none", "none", "out", "Element-changing ideas are private concepts without a stated refinery use or measurable yield.")
put("178", "none", "none", "out", "Sealed defense outline, kept as outline only. No civilian refinery role.")
put("179", "none", "none", "out", "Two sealed option cards, kept private. No refinery role found in the dossier links.")
put("180", "possible", "possible", "owed", "Private tuning notes may hold settings for the processes; not checked in detail here.", "Check private tuning notes for refinery settings.")
put("181", "none", "none", "out", "Helium GEM craft is a vehicle. No refinery stream.")
put("182", "heat measurement", "none", "out", "Jiggly hiss heat floor measures or interacts with heat in floors. No refinery process role stated.")
put("183", "possible", "possible", "owed", "Private science notes may include process ideas; not checked in detail here.", "Check private science notes for refinery ideas.")
put("184", "none", "none", "out", "Hunger and solvency models are economic models, not process inputs.")
put("185", "materials choice", "none", "out", "Interactive 3D periodic table is a reference tool for materials choice; it adds no stream by itself.")
put("186", "none", "none", "out", "Creature-form combos are armor and mobility forms. No refinery stream.")
put("N1", "none", "none", "out", "Movie app for religious texts. No physical stream.")
put("N6", "none", "none", "out", "Floating droplet data toy. No refinery stream.")

rows = []; missing = []
for n, priv in items:
    key = n.split("-")[0].split(" ")[0]
    if key not in S:
        missing.append(n); continue
    a, b, st, r, ow = S[key]
    rows.append(dict(item=n, private=priv, to_refinery=a, from_refinery=b, status=st, reason=r, owed=ow))
print("missing", missing, "count", len(rows))

def w(path, rows, priv):
    with open(path, "w", newline="") as f:
        c = csv.writer(f)
        c.writerow(["item", "direction_to_refinery", "direction_from_refinery", "status", "reason"])
        for r in rows:
            if r["private"] == priv:
                c.writerow([r["item"], r["to_refinery"], r["from_refinery"], r["status"], r["reason"]])
w("COMBOS-SCREEN.csv", rows, False)
w("private/COMBOS-SCREEN-PRIVATE.csv", rows, True)
with open("COMBOS-OWED.csv", "w", newline="") as f:
    c = csv.writer(f)
    c.writerow(["invention", "partner", "direction", "why_relevant", "source"])
    for r in rows:
        if r["status"] == "owed" and not r["private"]:
            c.writerow(["Oil refinery", r["item"], f"to refinery: {r['to_refinery']}; from refinery: {r['from_refinery']}", r["owed"], "dossier 121 Works with line, the messages, standing levers, or dossier links"])
with open("private/COMBOS-OWED-PRIVATE.csv", "w", newline="") as f:
    c = csv.writer(f)
    c.writerow(["invention", "partner", "direction", "why_relevant", "source"])
    for r in rows:
        if r["status"] == "owed" and r["private"]:
            c.writerow(["Oil refinery", r["item"], f"to refinery: {r['to_refinery']}; from refinery: {r['from_refinery']}", r["owed"], "private dossier"])
from collections import Counter
print(Counter(r["status"] for r in rows))
print("owed open", sum(1 for r in rows if r["status"]=="owed" and not r["private"]), "owed private", sum(1 for r in rows if r["status"]=="owed" and r["private"]))
