"""Phase 5 data: product lines, ten tier bands per line (B1 cheapest ... B10 top), kinds, deal types.
Everything here is the inventions/ideas/words only; the band placement is a proposed sorting (design rule: 'the sorting itself was delegated', brief 6A)."""
# kinds: IP, COMP (physical part), ASSY (assembly/system), SW, MAT (material), DOC (guide/data/library), SVC (site/service build), NDA (secret package)
# status: OK = offerable after the provisional is filed; LAB = needs lab proof/CFD/invention before sale as proven; PROJ = projection, not proven; CONCEPT = idea only, no product
def B(n, name, kind, status="OK", note=""):
    return dict(band=n, name=name, kind=kind, status=status, note=note)

LINES = []
def line(code, name, group, src, bands, trademark="", note=""):
    assert [b["band"] for b in bands] == list(range(1, 11)), code
    LINES.append(dict(code=code, name=name, group=group, src=src, bands=bands, trademark=trademark, note=note))

# ---------------------------------------------------------------- GROUP 1
line("OM", "Optical memory / chip line (TwinPath, HoldGate latch, prism, light-shaft, latch-timed control)", "G1", "PRODUCT-LADDER.md levels 0-39, section 12 (178 base offerings, 542 geo variants)", [
 B(1, "Free public-level guide and spec sheet; 1-16 bit single-lane dev parts (widths 1, 2, 4, 8, 16)", "DOC", note="ladder 'low-width' bucket; widths 1/300/800/1080 are the, 2-32 are fills under the direction"),
 B(2, "Cheapest components: latch cell/IP block (1), prism/turning element (2), detector (5), vented case (9)", "COMP"),
 B(3, "Components: light-shaft module (3), laser/LED source module (4), heat spreader (7), oval-pin cold plate (8), latch-timed controller (11), electrical buffer (14), heat-store module (13)", "COMP", note="oval-pin needs 3-D CFD before sale as proven"),
 B(4, "Specialist components and retrofit: ceramic/LTCC/AlN hermetic base (6), MHD/mag-bearing pump (10), radiator panel with sunshade/OSR (12), latch-only retrofit IP (0d), widths 32-128", "COMP", note="Ga supply risk on MHD; cost not yet modelled for several"),
 B(5, "Towers and small devices: single tower (15), tower array/base (16), small device 143 W / 301 W (17), edge card (18), widths 256-1,080", "ASSY", "LAB", "hollow-core towers need invention; small-build cost not modelled"),
 B(6, "Optical CPU package (19), cut-down builds, Gen-1 packages (20), Gen-2 cheapest/fastest (21) = cheapest hardware to market", "ASSY"),
 B(7, "Gen-2 cost-cap / in-between (22), mid / value cells (23), board (25), tray/node (26), IP bundles 0b process and 0c latch-timed control firmware", "ASSY"),
 B(8, "Gen-2 Best T4 headline package (24), Gen-2.5 packages (36), 12-site rack (27), 16-site rack (28), environment variants (30), IP bundle 0 core optical-memory IP", "ASSY", note="Gen-2.5 is a projection"),
 B(9, "Pod / data-centre module (29), full turnkey equipment (31), Gen-3 packages (37)", "SVC", "PROJ", "pod not modelled as own SKU; Gen-3 needs lab proofs"),
 B(10, "Gen-4 packages (38); Gen-5 (39) concept only", "ASSY", "PROJ", "Gen-5 has no knob set, no number, no product"),
], note="C/M/P apply at every band (C lowest, M middle, P best; not cut-downs)")

line("CPU", "Optical CPU package and CPU core (the seven core cards, big/small brains)", "G1", "CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md; group-1 report section 6", [
 B(1, "Free public-level CPU guide: order-to-answer steps, how the filter layers bounce faults", "DOC"),
 B(2, "Core spec sheet and test vectors (math unit, registers, timing) for evaluators", "DOC"),
 B(3, "Core IP blocks: math unit, register file with spare share, near-memory rule (most-used stay, timers send back)", "IP", note="registers/timing/near memory/cores are PARTLY solved; open items listed in the group-1 report"),
 B(4, "Core cluster design kit (core count and size classes 1-3, assumed budgets)", "IP", "LAB"),
 B(5, "Single optical-CPU tile (core + near memory + latch-timed control)", "ASSY", "LAB"),
 B(6, "Optical CPU package on bridge base (+$470-1,410 est., A)", "ASSY"),
 B(7, "CPU package with memory towers (7.5x to 60x a top server chip, A)", "ASSY"),
 B(8, "Server board / tray with optical CPU package(s)", "ASSY"),
 B(9, "CPU rack / pod (with 12-site memory racks)", "SVC", "LAB"),
 B(10, "Big/small brain structure (mains with sub-brains on a central store) as licensed architecture", "IP", "LAB", "what the brains are made of and where they sit is still open"),
])

line("QX", "Qubits / quantum support (classical readout, cold stage, linked holders, single-photon source, quantum-memory analog)", "G1", "group-1 report section 5; link2/photon2/qmem/coldstage runs", [
 B(1, "Free public-level quantum-support guide (what is and is not claimed; no advantage claimed)", "DOC", note="no-cloning and classical-correlation limits stated"),
 B(2, "Readout rule kit: shadows, k-of-n majority, retries (error vs time per op)", "SW"),
 B(3, "Cold-stage wiring-load calculator and line-load data (4 K load, fibre base)", "SW"),
 B(4, "Holder-link kit: 2-3 holders, same/mixed kinds, all/vote rule", "COMP", note="linked holders are classical correlated, not entanglement"),
 B(5, "Cold-stage module: insulation, thin spread-out layers, scaled-down sims ()", "ASSY", "LAB"),
 B(6, "Heralded single-photon source module with ten selectors (prism+angles, key catches, volleys, frequencies, vibration/sound, energy, magnetics, gravity, forced gravity)", "ASSY", "LAB", "single photons only by probabilistic heralding; gravity has no practical effect on photons"),
 B(7, "Quantum-memory analog block (hold gates + extra latch, )", "ASSY", "LAB"),
 B(8, "Sensing module (the sensors; d' and detect rate)", "ASSY", "LAB"),
 B(9, "Quantum-control rack (classical control, readout, cold stage, link)", "SVC", "LAB"),
 B(10, "Full quantum-support system (control + cold stage + source + memory analog)", "SVC", "PROJ", "no qubit, code or fridge exists in the words"),
])

line("TH", "Thermal stack: TIM compound, bond-fill film, top spreader foil, base plate (diamond replacements), cooling loops, freezer-enhanced cooling, heat store", "G1", "group-1 report sections 4, 7, 8; materials M1-M6", [
 B(1, "Free public-level thermal guide and material data sheets (the materials only)", "DOC"),
 B(2, "TIM filler compound (U1; liquid-metal base, bond line tuned; diamond powder baseline)", "MAT"),
 B(3, "Bond-fill film (U2) and top spreader foil (U3, 40 mm / 0.5 mm)", "MAT"),
 B(4, "Base plate / spreader (U4, 100 mm, 5 mm; silicon-matched)", "COMP", "OK", "very large diamond plates are not buildable at this size (flag)"),
 B(5, "Cold plate with oval pins; heat-store module (latch-predicted PCM)", "COMP", "LAB"),
 B(6, "Loop coolant package (liquids and gases, 1 mm channel) with pump / MHD option", "ASSY"),
 B(7, "Freezer-style common refrigeration enhanced with the ideas (per climate)", "ASSY"),
 B(8, "Rack-level thermal stack (spreader + plate + loop + store + vented case)", "ASSY"),
 B(9, "Site cooling plant (sea/lake/fjord, ice store, heat export)", "SVC"),
 B(10, "Space thermal stack: radiator panel with sunshade/OSR, 960 m2/MW at 45 C", "ASSY", "LAB"),
])

line("SN", "Light manipulation and sensing ideas ()", "G1", " list; photon2_race", [
 B(1, "Free public-level explainer for each selector (what it does and does not do)", "DOC"),
 B(2, "Selector data sheets with worst/middle/best results", "DOC"),
 B(3, "Prism-and-angles element (turning faces at 45 deg)", "COMP"),
 B(4, "Key-catch and volley filter elements", "COMP", "LAB"),
 B(5, "Frequency and energy selector elements", "COMP", "LAB"),
 B(6, "Vibration/sound (acousto-optic) and magnetics (Faraday) selectors", "COMP", "LAB"),
 B(7, "Gravity / forced-gravity selector", "COMP", "CONCEPT", "no practical effect on photons; kept as a tested idea, not a product"),
 B(8, "Combined selector stack (top-3 combos from the supermax pass)", "ASSY", "LAB"),
 B(9, "Sensing station using the stack", "ASSY", "LAB"),
 B(10, "Integrated light-manipulation platform", "SVC", "PROJ"),
])

line("KL", "Keys-locks-clocks, derating, reliability and compare ideas (cross-cutting IP)", "G1", "KEYS-LOCKS-CLOCKS, DERATING docs; sealed-25 groups", [
 B(1, "Free public-level explainer: keys, locks, clocks and derating in plain words", "DOC"),
 B(2, "Derating tables (what to run below its limit, worst/middle/best)", "DOC"),
 B(3, "Key/lock/clock rule set as licensable method", "IP"),
 B(4, "Reliability scrub/vote/decouple method kit", "SW"),
 B(5, "Compare-and-verify harness (the race method: worst case first, observer-learned order)", "SW", note="software side is Syldrun; see line SW"),
 B(6, "Reliability module for a package (hardware voter, master reference)", "COMP", "LAB"),
 B(7, "Reliability package for a rack", "ASSY", "LAB"),
 B(8, "Reliability design service (NRE)", "SVC"),
 B(9, "Reliability plan for a site", "SVC"),
 B(10, "Full reliability architecture licence (all of the above)", "IP"),
])

line("NL", "Nature's libraries (plants, roots, fungi, helices; public knowledge, mapped to the parts)", "G1", "BIOMIMETIC-LIBRARIES-2026-11-18.md", [
 B(1, "Free plants/roots/fungi library (51 entries) and helix library (41 entries) as plain lists", "DOC", note="nature's designs are prior art: not patentable/licensable as IP; sold only as data/mapping"),
 B(2, "Mapping sheets: library entry to the part (heat, structure, fluid)", "DOC"),
 B(3, "Murray's-law tree manifold data pack (12-42x lower pressure drop)", "DOC", note="published prior art; the data pack is the product"),
 B(4, "Leaf-vein loop and other top-six mapping packs", "DOC"),
 B(5, "Sim kit B1-B16 (16 sims at five size tiers)", "SW"),
 B(6, "Design-service: apply library to a customer part", "SVC"),
 B(7, "Library subscription with updates", "DOC"),
 B(8, "Training pack", "DOC"),
 B(9, "Custom library for a field", "DOC"),
 B(10, "Full library plus sims plus service bundle", "DOC"),
], note="knowledge/data product only; no IP claim")

# ---------------------------------------------------------------- SOFTWARE (the S1-S10, exact)
SW_ROWS = [  # (band, chip, line, package, pieces, price, region)
 (1, "T1 Edge, cheapest", "Commercial", "Starter hybrid + free pure version", "guide", "free", "worldwide"),
 (2, "T2 Workstation", "Commercial", "Starter hybrid + free pure version", "guide", "free", "worldwide"),
 (3, "T3 Datacentre, cheapest", "Commercial", "Starter hybrid + free pure version", "guide", "free", "worldwide"),
 (4, "Value T4, cheapest", "Commercial", "Middle hybrid 1", "test kit", "free", "US free; abroad free only if judged safe per product and country, else first paid tier abroad"),
 (5, "Best T4, cheapest", "Commercial", "Middle hybrid 2", "test kit", "paid", "paid, abroad allowed"),
 (6, "T3 Datacentre, best-in-slot", "Commercial", "Middle hybrid 3", "test kit", "paid", "paid, abroad allowed"),
 (7, "Value T4, best-in-slot", "Commercial", "Middle hybrid 4", "test kit + tool", "paid", "US only by default; allies/others only under special NDAs and contracts"),
 (8, "Best T4, best-in-slot", "Commercial", "Full new CUDA", "tool + translator", "paid", "US only by default; maybe allies/others under special NDAs and contracts"),
 (9, "Military (generic) line", "Military", "Full new CUDA", "translator + tool", "paid", "US only"),
 (10, "Private line", "Private", "Full new CUDA", "translator + tool", "paid", "US only"),
]
line("SW", "Syldrun software stack (S1-S10: guide, test kits, tool, translator; unlocks run from main servers)", "SW", "swstack/tiers.py (the 9:18-10:46 AM answers; brief 6A/6C)", [
 B(n, f"S{n}: {pk} ({pc}); follows chip tier {chip}", "SW" if n >= 4 else "DOC", "OK", f"design rule: {rg}; price: {pr}") for (n, chip, ln, pk, pc, pr, rg) in SW_ROWS
], trademark="SYLDRUN", note="S9 = Military (generic), S10 = Private; S1-S8 are Commercial")

# ---------------------------------------------------------------- GROUP 2
line("MT", "Materials library (M1 coolant, M2 heat store, M3 cover, M4 surface, M5 structural, M6 baseplate, M7 superconductor link) and every one of the materials", "G2", "work-race2 lib2.MAT (the materials, src H and S), models2 M1-M7", [
 B(1, "Free public-level data sheet per material (the materials only)", "DOC"),
 B(2, "Sample / test-coupon kit of one material", "MAT"),
 B(3, "Bulk supply of one cheap material (sourcing, not invention)", "MAT"),
 B(4, "Bulk supply of a costlier or specialty material", "MAT"),
 B(5, "Formulated blend / compound (the combos, e.g. TIM, PCM heat store, cover stacks)", "MAT"),
 B(6, "Engineered part from a material (plate, foil, film, panel)", "COMP"),
 B(7, "Material system for an item (coolant package, cover stack, surface coating, structural kit)", "ASSY"),
 B(8, "Superconductor link / cryogenic conductor system (M7)", "ASSY", "LAB"),
 B(9, "Material-selection licence (the top-3 winners per item, worst/middle/best)", "IP"),
 B(10, "Full materials programme licence plus data subscription", "IP"),
], note="per-material rows are in the materials appendix (cost band 1-10, cheapest at bottom)")

PPA = [
 ("P1", "Self-propelled long-body service and care vehicle with interlocked deployable work bay (PPA-1)", "STARHITCH, LIFEHAVEN",
  ["Free public guide: bay states S0-S6 and interlock logic in plain words", "Interlock-channel data sheets and test cases", "Deployment controller (independent interlock channels, e-stop)", "Deployable work bay module (expandable wall, stretcher path, door)", "Robot-arm service bay kit", "Care space kit (stretcher path, patient-access door, evacuation route)", "Towed test body with the same bay and interlocks", "Service vehicle (work bay + robot arm)", "Care vehicle and combination vehicle (service bay + care space)", "Fleet / programme licence"]),
 ("P2", "Floating fibre-ice module with embedded buoyancy cells and thermosyphon cooling, foam-cored pontoon (PPA-2)", "",
  ["Free public guide: ice-module concept and monitoring in plain words", "Fibre-ice mix data sheet and cure schedule (public level)", "Buoyancy-cell grid kit", "Thermosyphon and insulation kit with backup chiller", "Monitoring and control loop (temperature sensors, strain gauges, controller)", "Warm-water pontoon (foam-cored cementitious)", "Floating module 100", "Combined platform (modules + pontoons)", "Launch-and-cure yard method licence", "Fleet / programme licence"]),
 ("P3", "Lightweight hull: laser-welded steel sandwich panels, steel-cement-steel shell, composite superstructure, foam-glass flood-limiting voids (PPA-3)", "",
  ["Free public guide: sandwich-panel hull ideas in plain words", "Panel data sheet (public level)", "Laser-welded sandwich panel (deck/bulkhead)", "Steel-cement-steel shell panel", "Foam-glass void block set", "Composite superstructure kit", "Hull section (panels + shell + voids)", "Full floating structure hull", "Shipyard method licence (steps S1-S7)", "Fleet / programme licence"]),
 ("P4", "Co-located power island and modular compute campus with curtailable export tie, DC distribution, warm-water cooling, heat export (PPA-4)", "WELLSPRING",
  ["Free public guide: power-plus-compute campus in plain words", "Curtailment-sequence data sheet and test cases", "Controller (curtailment steps S1-S5)", "Closed cooling-loop kit (dry coolers, heat pumps, thermal store)", "Factory-built compute block (power skid + cooling skid)", "Power island module", "Campus (island + tie + blocks)", "Campus with fab co-location", "Campus method licence", "Fleet / programme licence"]),
 ("P5", "Orbital solar compute blocks (dawn-dusk orbit) and rechargeable energy return packs (PPA-5)", "SUNREACH",
  ["Free public guide: orbital compute and return packs in plain words", "Thermal-path and data-path data sheets (public level)", "Radiator and solar-array kit", "Ground scheduler and station software", "Return-pack (rechargeable energy pack) unit", "Compute rack for orbit", "Orbital compute block", "Block + return packs + charging port", "Return-pack cycle method licence (steps S1-S5)", "Constellation / programme licence"]),
 ("P6", "Multi-fab industrial park: standard fab-shell kit, shared gas island, precast yard, power island (PPA-6)", "SWIFTFORGE",
  ["Free public guide: fab park in plain words", "Fab-shell kit data sheet (public level)", "Shared specialty-gas island kit (helium recovery)", "Power island with standard-rating transformers", "Standard modular fab-shell kit", "Precast yard method", "Building method licence (steps S1-S6)", "One fab building (shell + gas + power)", "Multi-fab park", "Park programme licence"]),
]
for code, nm, tm, items in PPA:
    kinds = ["DOC", "DOC", "COMP", "COMP", "COMP", "COMP", "ASSY", "ASSY", "IP", "IP"]
    if code == "P1": kinds = ["DOC", "DOC", "COMP", "ASSY", "ASSY", "ASSY", "ASSY", "ASSY", "ASSY", "IP"]
    if code in ("P2", "P3"): kinds = ["DOC", "DOC", "COMP", "COMP", "COMP", "COMP", "ASSY", "ASSY", "IP", "IP"]
    if code == "P4": kinds = ["DOC", "DOC", "COMP", "ASSY", "ASSY", "ASSY", "SVC", "SVC", "IP", "IP"]
    if code == "P5": kinds = ["DOC", "DOC", "COMP", "SW", "COMP", "ASSY", "ASSY", "ASSY", "IP", "IP"]
    if code == "P6": kinds = ["DOC", "DOC", "COMP", "ASSY", "ASSY", "IP", "IP", "SVC", "SVC", "IP"]
    line(code, nm, "G2", f"02-patents/PPA-{code[1]}-*.md; models2 PPA-{code[1]}", [
         B(i + 1, items[i], kinds[i], "LAB" if (code in ("P5",) and i >= 5) or (code == "P2" and i >= 6) else "OK") for i in range(10)], trademark=tm)

# ---------------------------------------------------------------- TRADE SECRET / NDA PACKAGES (MARKET-MAP)
TS = [("TS1", "Exact process recipes (bond ramps, sinter, underfill, AR coats, coolant additives)", "any"), ("TS2", "Tool and factory settings", "any"),
      ("TS3", "Test-sorting thresholds, bin maps, burn-in profiles", "any"), ("TS4", "Supplier setups and qualified-vendor lists", "export review before any foreign national"),
      ("TS5", "Cost, yield-learning and pricing models", "any"), ("TS6", "US-only secret-line know-how", "US only"),
      ("TS7", "Production BIST vectors / handler gains (gray item; counsel decides)", "counsel"), ("TS8", "Production tooling millimetres and measured field / stack-up maps (gray item; counsel decides)", "counsel")]

# ---------------------------------------------------------------- NUCLEAR (kept separate)
NUC = [("N1", "Site steam extraction driving absorption cooling (site-level)"), ("N2", "Ice / thermal store buffering a flat-running site against data-centre cooling peaks"), ("N3", "Radiation-tolerant fibre sensing with hold-until-change reporting (non-safety side, advisory)")]

# ---------------------------------------------------------------- DEALS and kind eligibility
DEALS = [
 ("D01", "Outright sale of units", "hardware, kits, copies sold for a price"),
 ("D02", "Exclusive licence", "one licensee only, set field and region"),
 ("D03", "Non-exclusive licence", "many licensees"),
 ("D04", "Field-of-use licence", "one named field (the buyer fields in PROVISIONAL-*-FIELDS-OF-USE)"),
 ("D05", "Region-only (territory) licence", "US, allies or global, subject to export review"),
 ("D06", "Rental / lease", "time-limited use of equipment or a licence"),
 ("D07", "Subscription", "recurring fee with updates"),
 ("D08", "Per-use / per-unit royalty", "royalty on units made, runs or seats"),
 ("D09", "White-label / OEM", "buyer sells it under its own name"),
 ("D10", "Components only", "parts or modules without the system"),
 ("D11", "Kit (evaluation, dev or test kit)", "the S4-S7 style kits"),
 ("D12", "Full system / turnkey", "whole equipment or site"),
 ("D13", "Support / upgrade plan", "maintenance, updates, new generation upgrades"),
 ("D14", "Option to license / evaluation agreement", "time-limited, one field (BANKROLL-PRICING section A)"),
 ("D15", "Custom / flexible package", "design rule: flexible custom packages mixing any of the above"),
 ("D16", "Assignment (outright IP sale)", "counsel only, last resort; can end micro-entity status; run past David Shore / SSA first"),
 ("D17", "Joint venture / revenue share", "shared build or revenue, counsel drafts"),
 ("D18", "Contract R&D / custom build / NRE / design service", "paid engineering or a custom build for a customer"),
 ("D19", "Sole licence", "one licensee plus the licensor keeps its own right to use (between exclusive and non-exclusive)"),
 ("D20", "Time-limited (term) licence or sale-with-term", "fixed term: months, years, to end of patent life, or perpetual"),
 ("D21", "Revenue share", "share of the buyer's revenue or savings instead of (or on top of) a fixed fee"),
 ("D22", "Bundle / package deal", "several items sold or licensed together (packages K01-K16 and custom bundles)"),
 ("D23", "Staged-release / access-tiered licence", "deeper tiers released step by step, only to named top clients under NDA + contract + licence ( staged-release idea, as described by the parent)"),
]
# Y yes, C conditional (counsel / form / special terms), N no
ELIG = {  #            D01 D02 D03 D04 D05 D06 D07 D08 D09 D10 D11 D12 D13 D14 D15 D16 D17 D18
 "IP":   "N Y Y Y Y N Y Y Y N N N Y Y Y C Y Y Y Y Y Y Y",
 "COMP": "Y Y Y Y Y Y N Y Y Y Y N Y Y Y C Y Y Y Y Y Y N",
 "ASSY": "Y Y Y Y Y Y C Y Y Y Y Y Y Y Y C Y Y Y Y Y Y C",
 "SVC":  "C Y Y Y Y Y C Y C C N Y Y Y Y C Y Y Y Y Y Y C",
 "SW":   "C Y Y Y Y Y Y Y Y N Y N Y Y Y C Y Y Y Y Y Y Y",
 "MAT":  "Y N Y Y Y N C Y Y Y Y N Y Y Y N Y Y N Y Y Y N",
 "DOC":  "Y N Y Y Y N Y N Y N Y N Y N Y N N Y N Y N Y C",
 "NDA":  "N N Y Y Y N N N N N N N N Y Y N N Y N Y N Y Y",
}
ELIG = {k: v.split for k, v in ELIG.items}

# ---------------------------------------------------------------- STEPS (3 per item), VOLUME BANDS, TERMS, FEE STRUCTURES
STEPS = {  # kind -> (a, b, c)
 "DOC": ("summary", "full public guide", "guide + worked examples + updates"),
 "COMP": ("sample / evaluation unit", "production unit", "extended unit (higher class, longer warranty and support)"),
 "ASSY": ("evaluation unit", "production unit", "extended unit (higher class, longer warranty and support)"),
 "SVC": ("study / feasibility build", "standard build", "extended build (more capacity, full support)"),
 "IP": ("option / evaluation licence", "standard licence", "extended licence (wider field, sublicensable, upgrade rights)"),
 "SW": ("trial / limited seats", "standard licence", "extended licence (more seats, support, early access)"),
 "MAT": ("sample / coupon", "standard lot", "bulk or blend contract"),
 "NDA": ("summary under NDA", "full package under NDA", "full package + advisory sessions"),
}
VOLUME = {  # kind -> volume / quantity bands (units, seats, sites, kg, runs)
 "COMP": ["1 (evaluation)", "2-9", "10-99", "100-999", "1,000-9,999", "10,000+ (OEM volume)", "programme / fleet (negotiated)"],
 "ASSY": ["1 (evaluation)", "2-9", "10-99", "100-999", "programme / fleet (negotiated)"],
 "SVC": ["1 site", "2-3 sites", "4-10 sites", "11+ sites", "programme (negotiated)"],
 "IP": ["single product", "product family", "single field", "multi-field", "all fields in a region", "all fields, all regions the rules allow"],
 "SW": ["1 seat", "2-9 seats", "10-99 seats", "100-999 seats", "site", "enterprise", "unlimited within the region rule"],
 "MAT": ["sample (under 1 kg)", "lab lot", "pilot lot", "tonne lot", "multi-tonne contract"],
 "DOC": ["single copy", "team", "organisation", "unlimited within the region rule"],
 "NDA": ["one person", "one team", "one company (named)", "named group under a joint NDA"],
}
TERMS = ["1 month", "3 months", "6 months", "12 months", "18 months", "24 months", "36 months", "60 months", "120 months", "to end of patent life", "perpetual"]
FEES = {  # deal code -> fee structures (no numbers; anchors below are sourced comparables, labelled estimates)
 "D01": "price per unit; volume tiers; optional setup fee",
 "D02": "upfront fee + running royalty; minimum annual royalty; milestone payments; exclusivity premium",
 "D03": "upfront fee + running royalty; field-limited; annual fee",
 "D04": "upfront + royalty per field; separate price per field",
 "D05": "upfront + royalty per territory (US, allies, global); separate price per territory",
 "D06": "monthly or annual rent; deposit; minimum term; buy-out option",
 "D07": "monthly or annual fee per seat / node / site; updates included",
 "D08": "royalty per unit made, per run, per rack/package, per kW or per TB/s; minimum; cap",
 "D09": "price per unit to the OEM; branding fee; minimum order",
 "D10": "price per part; volume tiers",
 "D11": "kit price; free in the US for the free tiers (S4 rule); paid abroad as the first paid tier",
 "D12": "fixed price per full system; installation and commissioning fee; site fee",
 "D13": "annual support fee (percent of licence or fixed); upgrade fee per generation; per-incident fee",
 "D14": "option or evaluation fee for a set window; credited toward the later licence",
 "D15": "any mix of the structures above, written for the buyer",
 "D16": "one-time price; only with counsel (can end micro-entity status; Shore / SSA flag)",
 "D17": "contribution split; profit or revenue split; milestone funding",
 "D18": "fixed fee, time-and-materials, milestone payments; NRE credited toward a licence if agreed",
 "D19": "upfront + royalty (priced between exclusive and non-exclusive)",
 "D20": "fee scaled to term length; renewal option; end-of-term buy-out",
 "D21": "percent of revenue or savings; floor and ceiling; audit right",
 "D22": "bundle price below the sum of parts; add or drop items; per-package K01-K16",
 "D23": "stage fee per release stage; named-client NDA + contract + licence; each deeper stage priced separately",
}
ANCHORS = {  # published comparables already sourced in BANKROLL-PRICING.md (estimates; not quotes; no number invented here)
 "D14": "Univ. of Michigan startup option about $1,000 for 12 months; NASA evaluation licence $2,500 for 12 months (non-exclusive, no commercialisation); Commercify option $5k-$25k (BANKROLL-PRICING A, sec. 118-122) - estimates",
 "D03": "NASA non-exclusive upfront usually $5,000-$10,000 (startups may pay $0); Univ. of Washington non-exclusive: greater of 5% of project cost or $7,500 - estimates",
 "D02": "exclusive often priced higher than non-exclusive (a practitioner site says 30-100% higher; not a survey); Univ. of Washington exclusive: greater of 10% of project cost or $15,000 plus small tail royalty - estimates",
 "D20": "option windows in public programs run 12 months (examples above) - estimate",
}
STAGES = [  # Syldrun staged release (the S1-S10 rules; deeper tiers only for top clients under NDA + contract + licence)
 ("R0", "S1-S3", "public", "free worldwide guide (design rule)"),
 ("R1", "S4", "public in the US", "free in the US; abroad free only if judged safe per product and country, else the first paid tier"),
 ("R2", "S5-S6", "general paid", "paid, abroad allowed (export classification first)"),
 ("R3", "S7", "named customers", "US by default; allies only under special NDAs and contracts"),
 ("R4", "S8", "top clients only", "NDA + contract + licence + US government OK + lawyer OK; maybe allies"),
 ("R5", "S9", "cleared top clients", "Military (generic) line, US only"),
 ("R6", "S10", "cleared top clients", "Private line, US only"),
]

# ---------------------------------------------------------------- CROSS-CHIP SHARING / COMPENSATION () - line XC and add-ons
line("XC", "Cross-chip sharing and compensation (send to / take from other chips: workload, clock speed, power, heat/cooling, classical results)", "G1", "; xchip_race.py (brains, sensing , shadow pre-checks , linked holders, central store)", [
 B(1, "Free public-level explainer: what can and cannot be shared between chips (no qubit-state copying; heat only along real thermal paths)", "DOC", note="physics limits stated"),
 B(2, "Compensation data sheets and sim results (worst/middle/best) per chip family", "DOC"),
 B(3, "Sensing-only monitor: per-chip temperature, speed and error readout fed to the brains ()", "SW"),
 B(4, "Workload send/take module (move work between chips, shadow pre-check on)", "SW"),
 B(5, "Clock and power sharing module (speed up/down inside each chip's own limit; shared rail headroom)", "SW"),
 B(6, "Heat/cooling sharing kit (shared coolant loop; moves heat only through the real path, pump power counted)", "COMP", "LAB", "needs a real shared loop; 3-D CFD/thermal proof before sale as proven"),
 B(7, "Classical results and calibration sharing via the central store (qubit control chips: classical data only)", "SW"),
 B(8, "Full multi-chip compensation system (all of the above, brains-controlled)", "ASSY", "LAB"),
 B(9, "Compensation platform licence (method + software, all chip families)", "IP"),
 B(10, "Programme licence: compensation across a whole rack, campus or constellation", "IP", "LAB"),
], note="add-on to the lines in ADDONS below; each add-on has 3 steps like any tier")
# ---------------------------------------------------------------- COMBINED AI STACKS (, , ): the pieces put together with Syldrun; modelled only
line("CS", "Combined AI stack packages (the memory feed, CPU and core, cross-chip send/take, Syldrun brains, cooling and routing together; modelled against public GPU/HBM stacks)", "G1", "COMBINE-AI-SI-2026-11-19.md; work-combine-2026-11-19 (, , )", [
 B(1, "Free public-level explainer: what a combined stack is and what the model does and does not show (no mechanisms)", "DOC", note="modelled only; ingest multiple is an assumption"),
 B(2, "Result sheets: combined stack vs the public baseline, worst / middle / best, per standard workload", "DOC"),
 B(3, "Stack configurator: choose which of the pieces to combine and see the modelled result", "SW"),
 B(4, "Iso-bandwidth software package: cross-chip send/take + Syldrun brains + the CPU core on a customer's own racks (modelled +2% to +10% speed)", "SW"),
 B(5, "Memory-feed package at the same bandwidth: the optical memory line in place of HBM power (modelled tokens per joule gain)", "COMP", "LAB", "needs lab proof; wall-power figures are the model values"),
 B(6, "Memory-feed package at 2x bandwidth ingest (what-if; depends on the compute dies accepting it)", "ASSY", "PROJ", "projection: the ingest multiple is an assumption"),
 B(7, "Rack package: memory feed + routing + thermal compound + cooling loop + sharing + brains (2x ingest what-if)", "ASSY", "PROJ", "projection"),
 B(8, "Rack package at 8x ingest (what-if)", "ASSY", "PROJ", "projection; the largest modelled numbers rest on the ingest assumption"),
 B(9, "Combined-stack licence (method + software + memory feed)", "IP", "LAB"),
 B(10, "Programme licence: combined stacks across a whole rack, campus or constellation", "IP", "PROJ"),
], note="every candidate combination is Syldrun-found and needs the pick or tweak for inventorship; no new AI/SI model or algorithm is claimed")

line("LK", "Lock stack (SWi): the lock (keys, locks, clocks, sealed zone) + constant shadow rerouting + interceptors + redundant filter layers + mazes to dead ends + quarantine, erase, scramble, falsify + staging of all inbound traffic in temp shadow clouds (inside the defended system only)", "SW", "C6-CARD-ANSWERS-2026-11-19.md part B; work-c6-2026-11-19/lock_battery.py (, , , )", [
 B(1, "Free public-level explainer: how a moving-shadow lock works and what a test battery can and cannot show (no mechanism detail)", "DOC", note="tests show held against what was tried, not perfection"),
 B(2, "Test-battery result sheets: nine public attack classes, hold rate, detection, false positives, overhead, worst / middle / best", "DOC", note="stand-in numbers [A]"),
 B(3, "Battery runner: the design against the nine public attack classes on the customer's own test bench", "SW"),
 B(4, "Redundant filter-layer module (1 to 3 layers; defence in depth)", "SW"),
 B(5, "Shadow reroute and decoy module (rate and decoy count set by the stack choice)", "SW"),
 B(6, "Interceptor set: block, absorb, bounce back (refuse and return only), scramble", "SW", note="no counter-attack on outside systems; counsel reviews the bounce-back wording"),
 B(7, "Mazes to dead ends plus quarantine in encrypted storage with erase / scramble / falsify (handled only inside the defended system)", "SW", "LAB", "legit traffic wrongly mazed or quarantined is a measured cost; erase destroys wrongly quarantined legit data"),
 B(8, "Full lock stack (balanced, max-hold or light configuration of the top three)", "SW", "LAB", "modelled only; needs a real red-team test"),
 B(9, "Lock-stack licence (method)", "IP", "LAB", "Syldrun-found combinations need the pick or tweak for inventorship"),
 B(10, "Programme licence for the lock stack with red-team data subscription", "IP", "PROJ"),
], note="every configuration is Syldrun-found and needs the pick or tweak for inventorship")

line("DM", "Diamond-replacement making methods (S4-4): cubic BAs film, the blends and molecule designs, public growth routes plus the process ideas", "G2", "C6-CARD-ANSWERS-2026-11-19.md part A; work-c6-2026-11-19/making_race.py (, , , )", [
 B(1, "Free public-level guide: what replaces diamond, public routes labelled public (CVT, MBE, CVD, sputter, epitaxy, bonding)", "DOC", note="public steps are public; arsenic handling note"),
 B(2, "Data sheets of the tested film materials (BAs, BAs + AlN, BAs + Si3N4) and the route scores worst / middle / best", "DOC"),
 B(3, "Route chooser: pick a making route by quality, yield, cost, scale, safety, today vs future", "SW"),
 B(4, "Lab coupons: BAs or blend film on sapphire or 3C-SiC (lab-size only)", "MAT", "LAB", "arsenic compound; handled under the inorganic-arsenic rules (OSHA 10 ug/m3)"),
 B(5, "Bond-fill film part: BAs film bonded or transferred (public bonding step) between dies", "COMP", "LAB"),
 B(6, "Spreader foil and thin-spread stack with insulation ()", "COMP"),
 B(7, "Layered stack with AlN or the blend for compound and bond-fill use (the layering)", "ASSY", "LAB"),
 B(8, "Seeded-CVT crystal slab spreader (small area, highest measured conductivity)", "ASSY", "LAB", "mm-size crystals only; area is the limit"),
 B(9, "Making-method licence (the process ideas with public routes, the picked route)", "IP", "LAB", "Syldrun-found; needs the pick or tweak for inventorship"),
 B(10, "Programme licence: film making across a fab park (the fab-park build is a future path with no method in the words)", "IP", "PROJ"),
], note="no method in the words for the the-only build; every combo is Syldrun-found")
ADDONS = {  # feature -> lines it applies to (where physics allows)
 "workload send/take": ["OM", "CPU", "QX", "SW", "P4", "P5", "P6"],
 "clock-speed up/down": ["OM", "CPU", "QX", "SW"],
 "power sharing (shared rail headroom)": ["OM", "CPU", "SW", "TH", "P4", "P5", "P6"],
 "heat/cooling sharing (real thermal path only)": ["OM", "CPU", "TH", "P4", "P5"],
 "classical results / calibration sharing (central store)": ["CPU", "QX", "SW", "KL"],
 "sensing monitor (brains)": ["OM", "CPU", "QX", "SW", "TH", "SN", "KL"],
}


# ----  / : "AI use (the words, )" field. Only where the invention, AS ALREADY DESCRIBED, is a compute/chip/cooling-of-compute item. No new mechanism, no optional idea.
AI_STATED = "the invention, as already described, applies to AI/SI training and inference workloads"
AI_LINES = {"OM": "chip line described as memory feed for compute", "CPU": "the CPU package and core", "QX": "the classical support for qubits/quantum (flag Q)", "XC": "the send-to/take-from other chips ()", "SW": "the Syldrun software stack", "P4": "the power island + compute campus (PPA-4)", "P5": "the orbital compute blocks (PPA-5)", "LK": "the lock stack (software that protects the Syldrun tiers), as already described,  and ", "DM": "the diamond-replacement making (thermal parts of the AI stacks), as already described", "CS": "the combined AI stacks (, : everything combined with Syldrun for AI/SI)", "TH": "the thermal stack and cooling, as already described", "SN": "the light-manipulation ideas, as already described", "KL": "the cross-cutting reliability ideas, as already described", "MT": "the materials, as already described", "P1": "the vehicle, as already described", "P2": "the ice module, as already described", "P3": "the hull, as already described", "P6": "the fab park (PPA-6), as already described"}
AI_NOT_STATED = {}
AI_NOT_HIS = {"NL": "public knowledge, not the invention: no AI-use statement"}
def ai_use(code):
    if code in AI_LINES: return f"AI use (the words,  + ; CONFIRMED): {AI_STATED} [{AI_LINES[code]}]"
    if code in AI_NOT_HIS: return f"AI use (): not stated; {AI_NOT_HIS[code]}"
    return f"AI use ( + ): {AI_NOT_STATED.get(code, 'not stated')}"


# ======================= FINAL RUN PATCH (18-19 Nov 2026): provenance corrections + new lines (the words)
_DM = next(l for l in LINES if l["code"] == "DM")
_DM["name"] = "Diamond-replacement: the-only options (AlN film with Cu pillars, graphite sheet, the pastes and blends) and making methods; BAs and the other optional-added materials are held as cards"
_DM["note"] = "provenance: the boron-arsenide film, the molecule designs and the repurposed growth ideas are NOT the until the owner answers the cards; the-only builds are the baseline. Diamond is not required: the-only options are compared with the card items in the final report."
for _b in _DM["bands"]:
    for _k in ("name", "note"):
        _b[_k] = _b[_k].replace("BAs film", "film").replace("(BAs, BAs + AlN, BAs + Si3N4)", "(the-only: AlN film with Cu pillars, graphite sheet; BAs variants held as a card)").replace("BAs or blend film", "the-only blend film").replace("cubic BAs film, ", "").replace("arsenic compound; handled under the inorganic-arsenic rules (OSHA 10 ug/m3)", "BAs variant only if the owner approves the card; handled under the inorganic-arsenic rules (OSHA 10 ug/m3)").replace("Seeded-CVT crystal slab spreader (small area, highest measured conductivity)", "Crystal-slab spreader (card item BAs only; held)")
for _l in LINES:
    if _l["code"] == "TH":
        for _b in _l["bands"]:
            if _b["band"] == 4: _b["name"] = "Base plate / spreader (U4, 100 mm; the-only: aluminium or copper-matched plates; a 5 mm diamond base plate is NOT buildable at that size and is not offered)"
    if _l["code"] == "MT":
        _l["note"] = "final run: the-only library (src H and S) plus sodium-ion cells, CFRP (the Wellspring and Pykrete v2 files) and the radiator OSR film (the ladder L12). The other card items are shown only in the analysis comparison."
def _mk(code, name, src, bands, note=""):
    line(code, name, "G3", src, [B(i + 1, *b) if isinstance(b, tuple) else b for i, b in enumerate(bands)], note=note)
line("CB", "Ceramic bases (the ladder level 6: ceramic / LTCC / AlN hermetic base; Cu pillars; CTE matching)", "G3", "PRODUCT-LADDER.md level 6; work-final fm.py base knob; final report section 6", [
 B(1, "Free public-level guide: why a matched-expansion base matters, with the-only options", "DOC"),
 B(2, "Data sheets: AlN, Si3N4, SiC, alumina, Cu and Al base options with thermal resistance and expansion mismatch", "DOC"),
 B(3, "Ceramic base tile (AlN or Si3N4), plain", "COMP"),
 B(4, "LTCC or AlN hermetic base with vias", "COMP"),
 B(5, "AlN base with Cu pillars (the-only fallback to the diamond-like film)", "COMP", "LAB"),
 B(6, "Matched-expansion base plate for a given die and package", "COMP", "LAB"),
 B(7, "Base plus TIM system (the pastes), tested together", "ASSY", "LAB"),
 B(8, "Rack-level base and cold-plate kit", "ASSY", "LAB"),
 B(9, "Base selection and design licence (worst / middle / best, the picks)", "IP", "LAB"),
 B(10, "Programme licence: ceramic bases across a build line", "IP", "PROJ")], note="results are model projections [A]; the-only options")
line("NM", "New media (the new gels, solids, gases, pastes, powders and scaffolds; the TS-M01 thermal paste)", "G3", " / IDEA-PRISM 18 Nov 6:48 AM; nm_screen.py (771 candidates screened)", [
 B(1, "Free public-level guide to the new-media families and how they were screened", "DOC"),
 B(2, "Screening results sheet: 771 candidates, the-only subset, flags", "DOC"),
 B(3, "Sample kit of one new paste or gel (lab size)", "MAT", "LAB"),
 B(4, "Aligned-flake paste (TS-M01 family) in the matrices (soy-ester, wax, silicone), bulk lot", "MAT", "LAB"),
 B(5, "Gel and solid media in the structures (scaffolds)", "MAT", "LAB"),
 B(6, "Engineered thermal part made from a new medium", "COMP", "LAB"),
 B(7, "Medium plus matched bond line, tested system", "ASSY", "LAB"),
 B(8, "Rack-level thermal media kit", "ASSY", "LAB"),
 B(9, "New-media selection and formulation licence (the picks)", "IP", "LAB"),
 B(10, "Programme licence: new-media library", "IP", "PROJ")], note="all values are screens, not lab data; selection open or tweaks for inventorship")
line("PK", "Pykrete chip cooling (the pykrete and ice-composite used as a cold sink for chip packages)", "G3", "src/pykrete.txt, src/pykrete-v2.txt; fm.py pyk knob", [
 B(1, "Free public-level guide to ice-composite cold sinks for chips", "DOC"),
 B(2, "Data sheet: melt time, thermal swing, mass per kW", "DOC"),
 B(3, "Test block of ice composite (lab)", "MAT", "LAB"),
 B(4, "Cold-sink module for one package", "COMP", "LAB"),
 B(5, "Rack-level cold-sink tray with refreeze loop", "ASSY", "LAB"),
 B(6, "Cold-sink plus liquid loop hybrid", "ASSY", "LAB"),
 B(7, "Site ice store feeding racks (the ice module)", "SVC", "PROJ"),
 B(8, "Pykrete cooling control firmware (Syldrun-timed)", "SW", "LAB"),
 B(9, "Pykrete cooling method licence", "IP", "LAB"),
 B(10, "Programme licence: ice-composite cooling plant", "IP", "PROJ")], note="rejection-temperature effect is a model value [A]")
line("QS", "Quantum parts in the AI stack (linked holders, secure quantum links, quantum timing, single-photon source, qubit support)", "G3", "; QUANTUM-PHOTONICS files; fm.py qp/ql knobs; AUDIT-MISSED section 3", [
 B(1, "Free public-level guide: what quantum parts do in an AI stack", "DOC"),
 B(2, "Result sheets: link success gain, timing, energy cost, worst / middle / best", "DOC"),
 B(3, "Classical readout and calibration software for quantum parts", "SW"),
 B(4, "Linked-holder module (the linked holders)", "COMP", "LAB"),
 B(5, "Secure quantum link module for racks", "COMP", "LAB"),
 B(6, "Quantum timing module (Qtime)", "COMP", "LAB"),
 B(7, "Single-photon source module", "COMP", "LAB"),
 B(8, "Rack-level quantum-secured fabric", "ASSY", "LAB"),
 B(9, "Quantum-parts selection licence", "IP", "LAB"),
 B(10, "Programme licence: quantum-secured AI fabric", "IP", "PROJ")], note="project has no qubit of the; these are the uses and pieces around qubits; model values [A]")
AI_NOT_STATED.update({c: "new line added in the final run; the combine uses it inside the AI stacks (line CS), but on record not yet confirmed an AI-use statement for it" for c in ("CB", "NM", "PK", "QS")})
