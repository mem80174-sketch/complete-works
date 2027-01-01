
import csv, re, json
T='repo-path/legal/filings-rigor-review-2026-12-28/work/txt/'
idx=list(csv.DictReader(open('repo-path/legal/filings-rigor-review-2026-12-28/FILINGS.csv')))

def figs(n):
    L=open(T+f'{n:02d}.txt',errors='ignore').read.splitlines
    out=[]
    for l in L:
        if re.search(r'\bFIG(?:URE)?\.?\s*\d', l, re.I) and re.search(r'\bis a\b|\bshows\b|\billustrat', l, re.I):
            s=re.sub(r'\s+',' ',l.strip)
            s=re.sub(r'^\[\d+\]\s*','',s)
            if s not in out:
                out.append(s[:140])
    return out

def parts(n):
    L=open(T+f'{n:02d}.txt',errors='ignore').read.splitlines
    out=[]
    for l in L:
        s=re.sub(r'\s+',' ',l.strip)
        if re.match(r'^(PART|Part)\s+[0-9IVX]', s) and 'SUMMARY' not in s and len(s)<160:
            if s not in out:
                out.append(s)
    return out

# Hand notes. Each missing item names search terms and result.
# status words avoided: ok, cleared, file-ready, covered, nothing is missing

notes = {}

def N(n, inside, wrong, missing, later, searched, limits):
    notes[n]=dict(inside=inside, wrong=wrong, missing=missing, later=later, searched=searched, limits=limits)

N(1,
 "Self-propelled service and care vehicle with an interlocked work bay. Drawings in the text: side cutaway of the vehicle body, deployment controller, states S0 to S6, care space with stretcher, combined service and care body, towed test body.",
 "No parts or drawing mismatch was rechecked line by line in this pass.",
 "ER trauma version with robots treating patients through AI or remote doctors (). Search terms: trauma, remote doctor, robot. 'remote doctor' has no hit in any of the 61 texts. 'trauma' hits in filings 42, 50, 55 and 61 are armor, trauma kits or care racks, not robots treating patients.",
 "Filing 21 calls the split body self-driving. That does not add the trauma robots.",
 "trauma; remote doctor; robot",
 "Drawing sheets themselves were not opened. Only the text of the filing was read.")

N(2,
 "Floating fibre-reinforced ice module with buoyancy cells and passive thermosyphon cooling, and a foam-cored pontoon. Drawings: module cutaway, thermosyphons, manufacturing steps, monitoring loop, warm-water pontoon, combined platform.",
 "The Dec 21 corrective module in filing 51 reuses numerals and calls the core a generic 'primary structural or functional core (200)' (51.txt:247-250). Earlier audit noted the pontoon is left out of that corrective module. Not rechecked against drawing sheets.",
 "No high-priority missing piece from the words was re-searched for this filing today.",
 "",
 "none for missing pieces",
 "Medium and low gap-audit items for this filing were not re-searched today.")

N(3,
 "Lightweight hull using laser-welded steel sandwich panels, foam-glass voids and supply-chain material sets. Drawings: midship section, sandwich panel, breached void, manufacturing, shipyard.",
 "Numeral 200 is used for a sandwich panel (03.txt:131, 'each panel 200') and again for pontoons (03.txt:219, 'pontoons 200').",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "numeral 200",
 "Medium and low items not re-searched today.")

N(4,
 "On-site power island and modular compute campus with battery-backed export tie, DC distribution and warm-water cooling.",
 "No numeral mismatch was rechecked line by line today.",
 "Earlier audit: giving energy back at peak or off-peak () appears as grid-peak trimming, and direct power export from the facility to the town is not described in the later Dataplex part. Not re-searched today.",
 "",
 "not re-searched today",
 "Medium item left as an earlier-audit lead.")

N(5,
 "Orbital solar compute blocks in a dawn-dusk orbit, with return packs. The text excludes beaming power to the ground.",
 "The exclusion of beaming is a change from the power-beaming idea, not a numeral error.",
 "Beaming power to the ground is not in this filing. Search was not repeated today; the earlier audit cites 05.txt:49-50.",
 "Beaming to Earth is in the Dec 21 HelioMesh filing, filing 50 (earlier audit cites 50.txt:210-211). The earlier Nov 23 date is the part that is not kept.",
 "earlier audit citation only",
 "Not re-searched today.")

N(6,
 "Shared-utility industrial park for several chip factories: fab-shell kit, shared gas island, power island.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "Medium and low items not re-searched today.")

N(7,
 "Optical memory that holds until the value changes, and faster paths for common values. Figures named in the text include a path family, a holding element beside a congestion point, and pulse handling.",
 "No numeral mismatch was rechecked today.",
 "Using top storage to line up bits from short and long paths (, ) is not stated in this Nov 23 filing, according to the earlier audit. Search terms today: synchronized release, release epoch, line up bits. 'synchronized release' and 'release epoch' hit only filing 60.",
 "Filing 60, Dec 27, has the synchronized release: 60.txt:1175 'release epoch' and 60.txt:3228 'arrivals from shorter paths until a synchronized release epoch'.",
 "synchronized release; release epoch; line up bits",
 "")

N(8,
 "Cone intake, inner door and indexing release. Figures: intake cone and inner door, fully open intake side.",
 "No numeral mismatch was rechecked today.",
 "HoldGates at the inner door () and the swirling release (). Earlier audit says the filing has a generic gate and a rotating door. Not re-searched with those words today.",
 "",
 "not re-searched today",
 "Medium items left as earlier-audit leads.")

N(9,
 "Multi-lane signal paths and branching inside a computing package. Figures include path family, trunk and branches, congestion channels, charged lanes, capsule carriers.",
 "No numeral mismatch was rechecked today.",
 "Road-reflector nodes along or under the path (). Earlier audit says this was not found, while nodes along a path and marks in the road are filed. Not re-searched today.",
 "",
 "not re-searched today",
 "Medium item left as an earlier-audit lead.")

N(10,
 "Rack-edge storage, front buffer and local recycle.",
 "No numeral mismatch was rechecked today.",
 "Earlier audit: pathways tilting inward to focal points, with the cache at the focal point (), and semiconductor cells or chain links inside the store, are not stated as described them. Not re-searched today.",
 "",
 "not re-searched today",
 "Medium items left as earlier-audit leads.")

N(11,
 "Function-specific material regions and a multifunctional rack frame.",
 "No numeral mismatch was rechecked today.",
 "Earlier audit: two-way power and the large outside plus small inside supply (, ) are not in this filing. Not re-searched today.",
 "",
 "not re-searched today",
 "Medium item left as an earlier-audit lead.")

N(12,
 "Control layer for the computing-package hardware.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "Medium and low items not re-searched today.")

N(13,
 "Computing enclosures shaped as racks, housings in shared coolant, and flood, empty and seal ports.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "Medium and low items not re-searched today.")

N(14,
 "Software bridge that migrates GPU programs between vendor and native platforms. Figures include tier ladder, sealed matching zone, one-way relay, rounding rule, branching routing.",
 "The Dec 21 corrective filing 51 replaces this design with a generic template in the follow-on. The earlier audit says the original filing 14 remains. Not rechecked line by line today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(15,
 "Defensive containment for malicious software agents, with owner-only stop.",
 "No numeral mismatch was rechecked today.",
 "Earlier audit: the DMZ, mesh keys, interceptors and mazes are in this filing, but were not carried into Part VI of the Dec 27 filing. That is a later-filing issue, not a hole in this one.",
 "Those security pieces are already in filing 15.",
 "none",
 "")

N(16,
 "Multi-chamber power and signal cable with boards wrapped around it. Many figures: cup groups, pyramids, path cross-sections.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(17,
 "Color-coded optical processor core, multi-lane signal converter and heat recovery.",
 "No numeral mismatch was rechecked today.",
 "November 20 engine options are discussed under My engine, not as a defect of this processor filing. Earlier audit tied some engine-option searches to this filing because of shared wording such as rifled joints. Search today for 'rifled throat' found no hit in any filing. 'rifled' appears in filings 17, 19 and 33 as optical joints or core shapes, not as the engine throat.",
 "",
 "rifled throat; rifled",
 "")

N(18,
 "Equal-length branching network shared across computing units.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(19,
 "Parts lists and assembly order for the software, containment, cable, processor and network filings.",
 "Earlier audit: this parts-list filing keeps optional design choice notes and lists unmatched numerals. The word 'unmatched' was not found in 19.txt today, so that earlier note was not confirmed by that word. The Dec 20 corrective filing 51 says it resolves 34 unmatched numerals (51.txt:939-945) but the earlier audit says it lists generic parts instead.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "unmatched",
 "Drawing sheets not opened.")

N(20,
 "Modular self-building factory of walking work units, plus civilian coastal and space add-ons in the same text.",
 "No numeral mismatch was rechecked today.",
 "Hurricane offshore wind drag array () is only referenced. Search terms: wind drag, drag array, offshore. Drag array 856 at 20.txt:675-676 'increases local drag in the water', not in the wind. Storm-energy harvesting (): search terms 'storm energy' and 'harvest storm' found no hit in any of the 61 texts.",
 "Tsunami counter-wave splitting is in filing 45, a later filing. That is a different invention from the hurricane wind array.",
 "wind drag; drag array; offshore; storm energy; harvest storm; kite",
 "")

N(21,
 "Parts lists and build methods for the vehicle, hull, campus, orbital, fab and optical-memory filings. Includes the Starhitch split body.",
 "Earlier audit: split-body parts lack numerals and drawings (21.txt:328-349), and leftover draft labels remain (21.txt:8-10). Not rechecked against drawing sheets today. Bracketed optional design choice notes were noted by the earlier audit at 21.txt:1058-1078.",
 "Starhitch assembly order and the floor that is itself the lift (, , ). Search terms: floor with lift, assembly order, battery on the sides. 21.txt:333 says 'floor stays closed as the work floor and lift base'. So the floor-as-lift wording is in this filing. The earlier 'not filed' statement does not hold for that phrase. the assembly order, as opposed to an optional order, was not separately confirmed today. 'battery on the sides' had no hit.",
 "",
 "floor.{0,40}lift; assembly order; battery on the sides",
 "Assembly-order comparison needs the messages read beside the filed order. Not finished today.")

N(22,
 "Parts lists and assembly order for the intake, path, storage and enclosure filings.",
 "22.txt:8 still says 'UNFILED DRAFT'. Earlier audit also notes optional design choice notes left in the text.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "UNFILED DRAFT",
 "")

N(23,
 "Ten small hardware improvements applied across earlier filings.",
 "Earlier audit: mismatched drawing sheets (23.txt:30-69). Drawing sheets were not opened today.",
 "Earlier audit: the dot-ledger design is filed only as a generic dot ledger. Not re-searched today.",
 "",
 "not re-searched today",
 "Drawing sheets not opened.")

N(24,
 "Pumped thin-fin liquid cooling block, with fin shape chosen by liquid and pump size.",
 "Earlier audit: the local drawing set does not match the specification. It describes 7 sheets labeled B-A1-cooling with numerals in the 300s, while 24.txt:35-65 lists eight figures with numerals 1200 to 1238. Drawing sheets were not opened today. 24.txt:263 starts a machine-made 'Coverage check' note that was left in the filed text.",
 "No high-priority missing piece from the words was re-searched for this filing today.",
 "",
 "none for missing pieces",
 "Performance: the later review (tests/t01-review/REVIEW.md) says the as-filed block, held to a 0.2 mm minimum and end-to-end flow, loses by about 9 percent, mostly because of end-to-end flow, and that with equal freedom that gap goes away. The filing's 'about 6.9 %' sentence (24.txt:163) is about header width over a v2 optimum, not that same comparison. So the 6.9 percent figure is not the number the retest contradicted.")

N(25,
 "Steam-heating retrofit that converts existing risers.",
 "No numeral mismatch was rechecked today.",
 "Earlier audit: the catalog does not say where steam comes from once the riser is cut off. Adjusted later: corrected hydronic to hydraulic, and that was not meant as the steam-source answer.",
 "",
 "not re-searched today",
 "")

N(26,
 "Parts list and assembly order for the self-building factory.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(27,
 "Building retrofits using flood-water cooling, an ice store and ventilated walls.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(28,
 "Catalog of rack, signal-path and compute variants.",
 "Earlier audit: catalog sections repeat one generic template with cut-off part names (28.txt:326-1324).",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "Template problem is a drafting defect, not a missing invention by itself.")

N(29,
 "Catalog of building, vehicle, water and field-robot variants.",
 "Earlier audit: all 24 sections use one template (29.txt:158-850), and two sections carry wrong dates.",
 "Giant spider carrier: the engines and batteries are only named (earlier audit cites 29.txt:707-712). Not re-quoted today.",
 "",
 "not re-searched today",
 "")

N(30,
 "Catalog of variants intended to add detail to generally named earlier features.",
 "Earlier audit: catalog template and cut-off part names; six sections carry wrong message ids and dates.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(31,
 "List of about 230 short variant and adopted-idea entries.",
 "Earlier audit: entries quote unrelated messages, and some quotes are optional summaries rather than the words.",
 "Four private making methods appear as short entries. Search terms: making cascade, layered making, trap-and-hold, stretch-bond. Hits: 31.txt:1501 trap-and-hold making; 31.txt:1898 layered making; 31.txt:1922 stretch-bond thin mat; 32.txt:581 making cascade. This is a privacy issue, not a missing piece.",
 "The same names are repeated in filings 36 and 40.",
 "making cascade; layered making; trap-and-hold; stretch-bond",
 "")

N(32,
 "Protective spacer on a prism face, plus about 127 short variant entries.",
 "Earlier audit: drafting note left in the filed text (32.txt:1623-1624), and mismatched quotes.",
 "Making cascade is named here (32.txt:581). Same privacy issue as filing 31.",
 "",
 "making cascade",
 "")

N(33,
 "Single-unit stacked processor with built-in memory, cooling and optics.",
 "Earlier audit: the M tier is labeled only as the second version.",
 "No high-priority missing piece was re-searched for this filing today.",
 "Moving cube rooms are in this filing (earlier audit cites 33.txt:473-575).",
 "none",
 "")

N(34,
 "Plug-in memory stick carrying stacked memory towers.",
 "No numeral mismatch was rechecked today.",
 "Earlier audit: versions with and without Syldrun were turned into a generic idle-gating control layer. Not re-searched today.",
 "",
 "not re-searched today",
 "")

N(35,
 "Six improvements: one-way optical gate, cargo hull, staged ballast, wall textures, isolation mount, keyed gating.",
 "35.txt:80-82 names first lock chamber 106 and second lock chamber 108. 35.txt:103-104 says 'three chambers'. Chamber count does not match.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "chambers",
 "")

N(36,
 "Common control firmware and safety module, plus parts lists and assembly steps for many earlier hardware filings.",
 "Earlier audit: catch-up section for the prism-face spacer has no drawing and only the C build.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(37,
 "Hexagonal game console with controllers, cartridges, holsters and the all-in-one display.",
 "Earlier audit: drafting note ends mid-sentence (37.txt:3672), and another note says a paragraph is to be changed (37.txt:3822).",
 "Split keyboard is only named. Search term 'split keyboard' hits filings 37 and 46, in sentences about mid-air split keyboard use and docking keyboard halves, not a description of the split keyboard design. Two-way PC booster: search terms 'boost either way' and 'two-way' did not find a tandem booster description. Earlier audit says the filing gives a port and a bandwidth figure.",
 "",
 "split keyboard; keyboard halves; tandem; two-way",
 "Performance, later console retest (tests/t08/RESULT.md): magnetic levitation as filed loses to a wired stand; the filed magnets are too strong and would float the console at 51 to 65 mm. Combined latest design loses: 6.9 kg and 992 W against 5.5 kg and 827 W, 109 against 111 fps.")

N(38,
 "Follow-on parts tables and assembly order for eleven earlier filings.",
 "Earlier audit: numeral 120 mislabeled; truncated table cells and a garbled assembly step (38.txt:930-1042); leftover drafting notes.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(39,
 "Follow-on drawings, parts lists and tamper protection for the cooling block, steam retrofit and related filings.",
 "Earlier audit: follow-on drawings are stacked labeled boxes.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "Drawing sheets not opened.")

N(40,
 "Section-by-section bills of materials and assembly order for chain-version filings.",
 "Earlier audit: internal rule label left in the text (40.txt:4961-4968); follow-on cites FIG. 1 for parts not drawn; build chains misdescribe the catalogs.",
 "Private making-method names are repeated here (40.txt:3675, 3851, 3856, 4223).",
 "",
 "making cascade; layered making; trap-and-hold; stretch-bond",
 "")

N(41,
 "Combined quantum computing systems, clustered domes and a crater-sea city. Parts: 4 K quantum computer, hex-body capsule domes, crater-sea city, open-middle trapped-ion quantum computer, pure 3D all-photonic quantum computer.",
 "Earlier audit: numeral and temperature inconsistencies, and a cryogenic trimmer placed in an ambient chassis. Not rechecked line by line today.",
 "Drilled cone-funnel prism for the 4 K computer: earlier parent review says it is filed in the same application for the other quantum types. Not re-searched today. Seabed mounds: filing 41 has many 'mound' hits, and the earlier parent review says the mound city there is on land.",
 "",
 "mound",
 "")

N(42,
 "Eleven-invention bundle: GEM, super cable, electric pickup, robot medical scans, interactive midair display, noise-reshaping walls, protective armor, gel computing.",
 "42.txt:363-404 calls the best mode a four-chamber cable but names three chambers: power chamber 204, data chamber 206, and coolant / self-healing chamber 208.",
 "Interactive holo additions ( to ): static-field screen, charged dust shell, safety field, grounded center rod, ambient air charge. Search terms: static-field, charged dust, dust shell, safety field, grounded center rod, ambient air charge. No hit in any of the 61 texts. GEM closer graphite spacing: filing 42 mentions graphite only as pyrolytic-graphite capsule shells and beads (42.txt:524, 2355), not as closer heat-channel spacing. 'closer spacing' has no hit in any filing.",
 "",
 "static-field; charged dust; dust shell; safety field; grounded center rod; ambient air charge; graphite; closer spacing",
 "AI vision watching video directly is in this filing: 42.txt has 'watched the video'. The earlier high gap was downgraded for that reason.")

N(43,
 "Six-part computing bundle: gel-held modules, unit arrays, light storage, one-way light entry, see-through relay, chaos cooling paths.",
 "43.txt:111 labels the placement range 'CH1-P01 through CH4-P28', while the earlier audit says the last placements are CH5-P26 to CH5-P28.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "range label",
 "")

N(44,
 "Six-part infrastructure bundle: buried data center, salt-liquid drying, hybrid energy store, waste-to-energy hubs, pipe protection, earth-sensing nodes.",
 "Earlier audit: cut-off parts-list phrases (44.txt:665-687). Chaos-cooling count: 44.txt is cited by the earlier audit as still saying 28 picks, against 27 in filing 43. Not rechecked today.",
 "Dataplex: the engines and fuels as power sources (). Search term 'dataplex' hits filings 42 and 59, not this filing's name in the text search used. The earlier audit says filing 44 uses ordinary gas engines. Not re-quoted today. Split cells: 'split cell' hits filing 44 many times. 'reactant' hits filing 44 once. Reverse recharging: 'in reverse' hits several filings, none of them filing 44. So reverse recharging was not found in filing 44 by that wording.",
 "",
 "dataplex; split cell; reactant; in reverse",
 "")

N(45,
 "Five-part bundle: stabilized vessels, mobile underwater tunnels, interlocking layers, anatomy sensing, gravity movers.",
 "No numeral mismatch was rechecked today.",
 "Inner-gyro ship: ionizing the shells and magnetic or reverse polarization on the shells (, ). Search terms: ionized inner/outer shell, reverse polarization, inner-gyro. 'inner-gyro' has no hit. 'reverse polari' hits filings 16, 30 and 36, not filing 45. Underwater barge tunnel seabed mounds (): 45.txt:749 lists 'seabed mound geometry and construction rate' as an item, which the earlier audit called an unmodeled leftover. The phrase is present, but it is not a described mound-city design.",
 "Tsunami counter-wave splitting is in this filing, according to the earlier audit (45.txt:373-392).",
 "ioni; reverse polari; inner-gyro; seabed mound; mound",
 "")

N(46,
 "Follow-on game console filing.",
 "No numeral mismatch was rechecked today.",
 "Split keyboard remains only named here (search 'split keyboard' hits filing 46).",
 "",
 "split keyboard",
 "")

N(47,
 "Follow-on all-in-one display filing.",
 "Earlier audit: internal drafting notes and a numeral slip; follow-on assembly cites wrong steps. No numerals or drawings for chimney screen, split and fold, center stand, legs and base. Drawing sheets not opened today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(48,
 "Dec 21 compute bundle: four selectable storage and compute modes, tamper protection, hybrid GPU runtime, AI vision.",
 "48.txt:1595 calls Tier M 'a multi-zone commercial chassis tamper mesh', while 48.txt:1612 defines Tier M as 'middle / military'. Earlier audit also notes repeated numerals and figure numbers, and a Tier M label on the vision design after the owner ruled out military versions.",
 "No high-priority missing piece was re-searched for this filing today.",
 "AI vision 'watched the video' wording is also in this filing.",
 "watched the video",
 "")

N(49,
 "Dec 21 filing. Two documents in 49.txt. The first is the space solar power relay chain, space platforms and trapped-ion and qubit versions. The second, starting near line 1902, has Parts 1 to 13: hybrid rocket feed, high-intake rocket engine, space spider, trapped-ion versions, levitation core, space waste, water delivery, bio-inspired space robots, grappler arms, drop pods, hurricane coastal protection, standalone qubit device, and Part 13 lopsided-yet-uniform molded qubits.",
 "Earlier audit: unrelated quotes, a stray timestamp and a wrong date in a catalog section (49.txt:716-732).",
 "Known example checked against the full text: the Dec 17 wording about molds and 'lopsided yet uniform' arches is in this filing. 49.txt:1864-1865 says 'lopsided-yet-uniform molded qubits with precision molds'. Part 13 starts at 49.txt:2510. 49.txt:2541 lists '1310: Precision qubit molds'. Search terms: lopsided, precision molds, arches, mold. So the earlier statement that this wording was not in the Dec 21 filing does not hold. The drawn engine is not here: search terms tripod nozzle, coolant chamber, hex shafts, moving engines found no hit in any of the 61 texts.",
 "",
 "lopsided; precision molds; arches; mold; tripod nozzle; coolant chamber",
 "")

N(50,
 "Dec 21 filing. HelioMesh space power network, then civilian twins groups, then later parts: sealed heat storage, self-reshaping lanes, heat-spreading seed, vault bridge, security hardware, and a probe stack.",
 "Earlier audit: numeral collision and broken code (50.txt:1091-1109); private claims cite a wrong numeral (50.txt:411); FIG. 6 label disagrees with the text. Drawing sheets not opened. The 16 civilian-twin systems are generic assistant drafts (earlier audit, 50.txt:1378-1887).",
 "Probe stack: the echo, prism splitting, light knots and stacked crystals (). Search terms: light knots, stacked crystals, prism split. 'light knots' and 'stacked crystals' have no hit in any filing. Vault bridge optical drives (): 'optical drive' has no hit in any filing. Drinking-water reserve ( to ): 'non-microbial' has no hit. 'water reserve' hits filing 50 as potable water reserves used as radiation shelter walls, which is not the sealed vacuum-kept reserve. Split cells in this filing are thermal storage only, per earlier audit of 50.txt:1930-1970. Self-refilling: 'self-refill' has no hit in any filing. Civilian twins flying helpers and mission hive: those phrases have no hit in any filing.",
 "Beaming power to Earth is in this filing's HelioMesh parts.",
 "light knots; stacked crystals; optical drive; non-microbial; water reserve; self-refill; flying helper; mission hive",
 "")

N(51,
 "Dec 21 follow-on drawing repairs and parts tables for seventeen earlier filings.",
 "Corrective module for the ice module reuses numerals and uses generic core wording (51.txt:247-250). Corrective module for the parts-list filing says it resolves 34 unmatched numerals (51.txt:941-945); earlier audit says it lists generic parts instead. Corrective follow-on for the GPU software bridge uses a generic template.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "unmatched",
 "")

N(52,
 "Coal-plant retrofit that turns ash, sulfur and waste heat into acid, minerals and building products.",
 "No numeral mismatch was rechecked today.",
 "Compression oven that crushes and melts (). Search term 'compression oven' has no hit in any filing. 'sub-furnace' hits filing 52. Earlier audit says the sub-furnace interception, sifter, ion knockdown and ultrasound are filed, and the compression oven is not. Parent review asked whether melting was dropped on purpose, because the filed design avoids melting ash into glass.",
 "",
 "compression oven; crush; sub-furnace",
 "")

N(53,
 "Split-arch landing catcher for spacecraft on the Moon or Mars.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "")

N(54,
 "Steel scrap furnace without graphite electrodes.",
 "No numeral mismatch was rechecked today.",
 "Earlier audit: engine tech is represented by a rocket-style down-draft loop and an ORC and thermoelectric loop. The drawn engine is absent everywhere.",
 "",
 "not re-searched today",
 "")

N(55,
 "Defense-adjacent protective, signature-management and robotic platforms, plus a military variant of the landing catcher. Described here only at the level of what the filing contains.",
 "No numeral mismatch was rechecked today.",
 "Antimatter trap Dec 20 uses were saved privately and stay conceptual. Not expanded here.",
 "",
 "none",
 "Protective items only. No weapon detail written.")

N(56,
 "Peaceful energy containment and passive safety concept, described generically.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "Civilian containment only.")

N(57,
 "Mineral refinery, hybrid battery, quick-release wheel, basalt rebar and modular transformer.",
 "No numeral mismatch was rechecked today.",
 "No high-priority missing piece was re-searched for this filing today.",
 "",
 "none",
 "Filed percentage claims in this filing (for example areal-density reduction) were not compared with a later retest today.")

N(58,
 "Horizontal vacuum and electrically heated mesh oil refinery. Part 1 sawtooth vacuum refinery, Part 2 all-electric charged-mesh pipe, Part 3 hybrid combo, Part 4 ceramic nanofilter, Part 5 byproducts hub.",
 "No numeral mismatch was rechecked today.",
 "Naphtha at each chamber dump in Design 2 (). Search terms: naphtha, dump. 'naphtha' hits only filing 58, 13 times. Earlier audit says Design 2 (58.txt:357-401) has naphtha only as the first cut.",
 "",
 "naphtha; dump",
 "Performance: filing says about 28 feet, an 84.4 percent height reduction versus a 180-foot tower, and a 42 percent footprint reduction (58.txt:85-86), and cuts startup time by half and sour water by 44 to 65 percent (58.txt:114). The later retest (tests/t07-review/RESULT.md) left out sloped floors, the tapered base and startup time, so those filed percentages were not checked by that retest. The retest does say Design 2 as filed, with no reflux at the dumps, has cuts overlapping by 69 to 167 C, and that naphtha at each dump is what brings purity to the baseline.")

N(59,
 "Fiber-reinforced ceramic panels and layered radiation shielding.",
 "No numeral mismatch was rechecked today.",
 "Alkali and alkaline-earth metals plus hydrogen (). Earlier audit downgraded this: the four-layer shield is filed, and the front layer names a generic metal-hydride ceramic. Not re-searched today.",
 "",
 "not re-searched today",
 "")

N(60,
 "Dec 27 compute filing. Parts include the HoldGate tensor engine and 3D compute cube, ceramic-hex sandwich panel, overflow lane, sandwiched lanes, 3D conical X-hub, security and CUDA fallback, Gem-Silicon hybrid, and a levitating console.",
 "Earlier audit: no parts list, assembly or drawing of its own for temp-cloud undo, four-way sensing, or sealed backup containers. The foams rendered as generic PVC foam. Not rechecked line by line today.",
 "GEM silicon hybrid and three-tier cladding written as gem material. Filing 60 line 198: 'passive gem or optical-crystal heat-spreading'. Line 971: 'crystalline gem or optical-crystal materials replace the bulk passive substrate'. Line 1246: 'copper with Gem-Silicon or hybrid cladding'. The word 'gemstone' has no hit. The filed wording uses 'gem' and 'Gem-Silicon', which is the misreading the earlier audit described. Closer graphite spacing: 'closer spacing' has no hit in any filing.",
 "Synchronized release for short and long paths is in this filing (60.txt:1175 and 3228).",
 "gem; gemstone; Gem-Silicon; cladding; closer spacing; synchronized release",
 "Performance: filing 60 says overflow lanes save '11.49% to 27.34% static power versus always-on wide lanes' (60.txt:68-69). Later whole-system test (tests/t12/RESULT.md): overflow lanes cut powered lane time about 25 percent against always-on lanes, and against idle power gating with the same wake delay they are about even. Filing 60 says sub-1 lanes deliver '85.38% energy savings compared to promoting sub-1 operands onto 512-bit wide lanes' (60.txt:444). The same retest says the 80 to 90 percent and thousandfold gains were against 512 and 1024-bit integers, and against floating point with the same fields it is the same arithmetic.")

N(61,
 "Rocket with a hull-integrated nozzle and reentry skirt, modular spacecraft pods, and materials applications.",
 "Earlier audit: secondary latch described generically (61.txt:541-542).",
 "The drawn engine ( to ): coolant chamber, hex or capsule shafts, tripod split nozzle, moving engines. Search terms: tripod nozzle, coolant chamber, hex shafts, moving engines. No hit in any of the 61 texts. November 20 options: 'rifled throat', 'welding sheets', 'movable nozzles' have no hit. Fuel and battery pairing with the rocket (): earlier audit says the fuels and batteries are filed separately, and only the pairing with the rocket is missing.",
 "",
 "tripod nozzle; coolant chamber; hex shafts; moving engines; rifled throat",
 "")

rows=[]
for rec in idx:
    n=int(rec['#'])
    note=notes[n]
    fgs=figs(n)
    pts=parts(n)
    inside=note['inside']
    if pts:
        inside += " Part titles found in the text: " + "; ".join(pts[:8]) + "."
    if fgs:
        inside += " Figure lines found: " + " | ".join(fgs[:4])
    rows.append({
        "filing": n,
        "plain_name": rec['Plain-English name'],
        "application": rec['Application'],
        "filing_date": rec['Filing date'],
        "what_is_in_it": inside,
        "what_is_wrong": note['wrong'] + ((" Performance: " + "") ),
        "performance_from_later_retests": "",
        "what_is_missing_compared_with_his_words": note['missing'],
        "later_filing_that_already_has_a_missing_piece": note['later'],
        "search_terms_used": note['searched'],
        "left_out_of_this_check": note['limits'],
    })

# put performance notes into the performance column where we have them
perf = {
24: "Later review tests/t01-review/REVIEW.md: as-filed block loses by about 9 percent, mostly because of end-to-end flow; with equal freedom that gap goes away. The filing's about 6.9 percent (24.txt:163) is a header-width comparison, not the same test.",
37: "tests/t08/RESULT.md: magnetic levitation as filed loses to a wired stand; filed magnets would float the console at 51 to 65 mm. Combined latest design: 6.9 kg and 992 W against 5.5 kg and 827 W.",
58: "Filing: 84.4 percent height reduction and 42 percent footprint reduction (58.txt:85-86); startup halved and sour water cut 44 to 65 percent (58.txt:114). tests/t07-review/RESULT.md left out sloped floors and startup time, so those percentages were not checked there. Design 2 as filed, with no reflux at the dumps, has overlapping cuts.",
60: "Filing: overflow lanes save 11.49 to 27.34 percent static power versus always-on wide lanes (60.txt:68-69). tests/t12/RESULT.md: about 25 percent against always-on lanes, and about even against idle power gating. Filing: 85.38 percent energy savings versus 512-bit wide lanes (60.txt:444). Same retest: those gains were against 512 and 1024-bit integers; against floating point it is the same arithmetic.",
}
for r in rows:
    r['performance_from_later_retests']=perf.get(r['filing'], "No later fair retest in tests/*/RESULT.md or PARENT-REVIEW.md was matched to a filed performance number for this filing in this pass.")

out='repo-path/legal/day-one-rebuild-2026-12-29/audit/FILING-LIST-2026-12-31.csv'
with open(out,'w',newline='') as f:
    w=csv.DictWriter(f, fieldnames=list(rows[0].keys))
    w.writeheader
    w.writerows(rows)
print('csv rows', len(rows))

md=[]
md.append("# Filing list for the January 13, 2027 attorney talk")
md.append("")
md.append("Prepared December 31, 2026. This list reads the 61 filed texts in repo-path/legal/filings-rigor-review-2026-12-28/work/txt/01.txt through 61.txt, with names, numbers and dates from FILINGS.csv in that same review folder.")
md.append("")
md.append("How to read it. 'What is in it' comes from the filed text: titles, part headings and figure lines. 'What is wrong' covers parts, numerals, drawings and drafting left in the text. 'Performance' quotes a filed number and the later retest only where a later retest spoke to that kind of claim. 'What is missing' is called missing only after a search of the filed texts, and the search terms are named. Where a point comes only from the earlier gap audit and was not searched again today, it says so.")
md.append("")
md.append("Drawing sheets were not opened. Drawing problems below are from the filed text or from the earlier audit, and that limit is stated on those filings.")
md.append("")
md.append("Correction on the qubit example. The December 21 filing, 49.txt, does contain the December 17 wording. 49.txt lines 1864-1865 say 'lopsided-yet-uniform molded qubits with precision molds'. Part 13 starts at line 2510, and line 2541 lists '1310: Precision qubit molds'. Search terms: lopsided, precision molds, arches, mold. The earlier statement that this wording was not found does not hold against the full 49.txt.")
md.append("")
md.append("## Counts from this pass")
md.append("")
md.append("- Filings listed: 61.")
md.append("- Filings where a parts, numeral, drawing or drafting problem was found in the text or carried from the earlier audit and spot-checked: see each filing. Spot-checked in the text today: filing 3 numeral 200 used twice; filing 22 still says UNFILED DRAFT; filing 24 has a machine-made coverage note left in the text; filing 35 says three chambers while naming two lock chambers; filing 42 says four-chamber while naming three; filing 43 placement-range label; filing 48 Tier M used two ways; filing 51 corrective modules.")
md.append("- Filings with a performance number compared with a later retest: liquid cooling fin block (24), hex game console (37), oil refinery (58), December 27 compute filing (60).")
md.append("- Missing pieces re-searched today are listed under the filings they belong to. Medium items from the earlier audit that were not searched again today are marked that way, and are not counted as confirmed missing.")
md.append("")

for r in rows:
    md.append(f"## {r['filing']}. {r['plain_name']}")
    md.append("")
    md.append(f"Application {r['application']}, filed {r['filing_date']}. Text read: {r['filing']:02d}.txt.")
    md.append("")
    md.append("What is in it. " + r['what_is_in_it'])
    md.append("")
    md.append("What is wrong. " + r['what_is_wrong'])
    md.append("")
    md.append("Performance. " + r['performance_from_later_retests'])
    md.append("")
    md.append("What is missing compared with the words. " + r['what_is_missing_compared_with_his_words'])
    md.append("")
    if r['later_filing_that_already_has_a_missing_piece']:
        md.append("Later filing. " + r['later_filing_that_already_has_a_missing_piece'])
        md.append("")
    md.append("Search terms. " + r['search_terms_used'])
    md.append("")
    if r['left_out_of_this_check']:
        md.append("Left out of this check. " + r['left_out_of_this_check'])
        md.append("")

md.append("## Left out of the whole list")
md.append("")
md.append("- Drawing image sheets were not opened.")
md.append("- Most medium and low items in the earlier gap audit were not searched again today.")
md.append("- No new simulation was run.")
md.append("- Older Project-tooling share conversations were not merged into the saved words.")
md.append("")
open('repo-path/legal/day-one-rebuild-2026-12-29/audit/FILING-LIST-2026-12-31.md','w').write('\n'.join(md)+'\n')
print('md lines', len(md))
