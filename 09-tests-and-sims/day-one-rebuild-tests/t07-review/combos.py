import csv, os, re, json
BASE = "/workspace/legal/day-one-rebuild-2026-12-29"
items = list(csv.DictReader(open(BASE+"/tests/all-things/ITEMS.csv")))
links = list(csv.DictReader(open(BASE+"/tests/all-things/LINKS.csv")))
rec = {}
for l in links:
    if l['item'] == '121' and l['standing_lever'] != 'yes' and l['link_type'] in ('works_with','dossier_names','his_message','message_map_tag'):
        rec.setdefault(l['partner'], l['source'])

MODELED = {
 '091': ("partner->refinery", "Sea-salt device brine train used as the crude pre-stripper: wash water recovery, salt drying, front metal capture."),
 '046': ("partner->refinery", "Syldrun control layer modeled as tighter overflash margin and pressure tuning within physical limits."),
 '006': ("partner->refinery", "Control layer modeled with the same margin and tuning calculation as Syldrun control."),
 '126': ("partner->refinery", "Fuel and power mixes: solid oxide fuel cell and fuel cell plus turbine hybrid on refinery off-gas for the electric design."),
 '116': ("partner->refinery", "Super-battery fuel cell stage on off-gas; storage shifting of cheap power."),
 '111': ("partner->refinery", "Hybrid battery and capacitor store shifting cheap off-peak power into the electric design."),
 '104': ("partner->refinery", "Ground engine combined heat and power unit on refinery off-gas."),
 '120': ("partner->refinery", "Hexformer-style staged retrofit: build alongside and tie in, avoided downtime."),
 '113': ("both", "Coal refinery shared acid leach: on-site sulfuric acid supply against leach demand."),
 '124': ("refinery->partner", "Radiation shielding feed: La and Ce recovered from spent FCC catalyst."),
 '115': ("refinery->partner", "Mineral refinery: vanadium and nickel recovery from crude metals."),
 'LEVER-REUSE': ("partner->refinery", "Recapture and reuse loops: naphtha reflux recycle, wash water recycle, acid reuse, FCC heat recovery."),
}
OWED = {
 '001': ("partner->refinery", "HoldGate and TwinPath could carry refinery sensor traffic; co-tagged in the messages."),
 '008': ("partner->refinery", "Optical processor core as control compute; co-tagged in the messages."),
 '038': ("partner->refinery", "Qubit devices for process optimization; co-tagged in the messages."),
 '076': ("both", "Dataplex above a buried refinery (): shared vault and heat exchange."),
 '085': ("both", "Water tunnel network brine mineral recovery and water supply."),
 '093': ("refinery->partner", "Underwater barge tunnel moving crude or products; co-tagged."),
 '094': ("refinery->partner", "Cargo hull carrying crude or products; co-tagged."),
 '114': ("partner->refinery", "Steel furnace heat recovery and self-healing linings on the sawtooth base."),
 '122': ("partner->refinery", "Ceramic panels as chamber lining and insulation."),
 '123': ("partner->refinery", "Ceramic-hex sandwich panel insulation."),
 '125': ("both", "New mats used elsewhere: refinery byproducts as feed, new mats as parts."),
 '142': ("both", "Device add-on catalog entries with heat or filter relevance, listed individually below."),
 '141': ("both", "Ten small improvements: item-level review for refinery use."),
 '143': ("both", "Building and vehicle add-on catalog: item-level review beyond keyword hits."),
 '144': ("both", "Short idea lists: item-level review beyond keyword hits."),
 '145': ("both", "Cross-cutting ideas: item-level review for refinery use."),
 '103': ("partner->refinery", "My engine: ground derivative modeled through the ground versions; engine core itself not applied."),
 '102': ("partner->refinery", "Hybrid rocket feed electric pumping as a pump-drive option."),
 '015': ("partner->refinery", "HyperID standalone as distributed sensing and control compute on each chamber."),
 '014': ("partner->refinery", "HyperID all-in-one as control compute."),
 '016': ("partner->refinery", "GEM as a heat-transfer or storage medium; needs GEM property data."),
 '011': ("partner->refinery", "Crystal unit as control compute or sensing."),
 'LEVER-MATS': ("partner->refinery", "The materials for mesh, rods and linings; needs measured properties."),
 '021': ("both", "Heat-activated split cells on FCC flue and overhead heat."),
 '020': ("partner->refinery", "Chaos cooling paths in the preheat exchangers."),
 '013': ("partner->refinery", "Liquid cooling fin block geometry for overhead condensers."),
 '067': ("both", "Faster concrete for vaults and refinery ash as concrete feed."),
 '072': ("partner->refinery", "Sunreach power for the electric design."),
 '074': ("partner->refinery", "Steam-heating retrofit practice for the steam system."),
 '077': ("refinery->partner", "Salt cooling dryer recharged by refinery waste heat."),
 '078': ("refinery->partner", "Waste-to-energy hubs taking coke or residue."),
 '079': ("partner->refinery", "Pipe protection on the buried pipe."),
 '082': ("partner->refinery", "Crater-sea city brine train."),
 '087': ("partner->refinery", "Hazmat handling for sour water and H2S."),
 '100': ("partner->refinery", "HelioMesh delivered power price for the electric design."),
 '101': ("partner->refinery", "Sun Ring delivered power price for the electric design."),
 '112': ("partner->refinery", "Interlocking layers for chamber shells."),
 '119': ("partner->refinery", "Basalt rebar in buried vaults."),
 '136': ("refinery->partner", "Food and farms using ammonium sulfate fertilizer."),
 '066': ("partner->refinery", "Construction fleet building the plant alongside."),
 '059': ("partner->refinery", "Sealed Syldrun layers in the control layer."),
 '127': ("partner->refinery", "Civilian nuclear heat and power for the electric design."),
 '176': ("partner->refinery", "Fusion heat and power supply."),
 '180': ("partner->refinery", "Private tuning notes for refinery settings."),
 '183': ("partner->refinery", "Private science notes for refinery ideas."),
 '167': ("refinery->partner", "Boron work queued after the oil design."),
 '169': ("partner->refinery", "Coated channels for fouling resistance in exchangers."),
 '172': ("partner->refinery", "Low-cost conductors for heating rods and mesh."),
}
CAT_OWED = {
 '142-i092': "Boiling liquids encased around parts using steam expansion, near the heat-powered moving parts idea.",
 '142-i100': "Copper heat relay between towers and filters between stages.",
 '144-i152': "Genset waste heat routed to site heat.",
 '144-i179': "Brine mineral recovery.",
 '144-i189': "Mineral pilot train for Mg, bromine and salt.",
 '144-i231': "Tire pyrolysis oil as a refinery co-feed.",
 '144-i143': "Syldrun fuel-choice router.",
 '143-i056': "Plastics without oil, as a competing product route.",
 '126-s02': "Replacing oil.",
 'HNFHEAT1': "Flameless high-efficiency conversion.",
 'HB1EAUTO1': "Choosing the cheaper heat source at the time.",
 'HGPFUEL1': "Plastic pyrolysis oil as co-feed.",
 'HSYLCTL1': None,
}
def purpose(it):
    p = os.path.join(BASE, it['source'])
    if not os.path.isfile(p): return ""
    t = open(p, encoding='utf-8', errors='ignore').read
    m = re.search(r'## Latest complete design\s*\n+(.+)', t)
    s = m.group(1) if m else ""
    s = re.sub(r'^Purpose:\s*', '', s)
    s = s.replace('\u2014', ',').replace('\u2013', '-')
    s = s[:110]
    return (s.rsplit(' ', 1)[0] if len(s) == 110 else s).rstrip(' .,')

pub, priv, owed, powed = [], [], [], []
for it in items:
    i = it['id']; nm = re.sub(r'\s*\(#.*?\)', '', it['name'])
    private = it['private'] == 'yes'
    if i == '121': continue
    kind = it['kind']
    if kind in ('dossier', 'candidate') or i in MODELED or i in OWED:
        if i in MODELED: st, (d, why) = 'modeled', MODELED[i]
        elif i in OWED: st, (d, why) = 'owed', OWED[i]
        elif i in rec: st, d, why = 'owed', 'both', 'Recorded partner of the oil refinery.'
        elif it['weapon_excluded'] == 'yes': st, d, why = 'out', 'none', nm + ' is left out by the standing scope (name only).'
        else:
            pp = purpose(it)
            st, d = 'out', 'none'
            why = f"{nm}: {pp}. No heat, power, feed or material stream into crude separation, and no stated use of refinery output." if pp else f"{nm}: no heat, power, feed or material stream into crude separation."
    else:
        if i == 'HSYLCTL1': st, d, why = 'modeled', 'partner->refinery', 'Syldrun control knob, modeled with the control layer.'
        elif i in CAT_OWED: st, d, why = 'owed', 'both', CAT_OWED[i]
        else: continue
    row = dict(id=i, name=nm, kind=kind, status=st, direction=d, reason=why)
    (priv if private else pub).append(row)
    if st == 'owed':
        (powed if private else owed).append(dict(invention='Oil refinery', partner=nm, direction=d, why_relevant=why, source=rec.get(i, it['source'])))
for lid in ('LEVER-REUSE', 'LEVER-MATS'):
    if not any(r['id'] == lid for r in pub):
        st = 'modeled' if lid in MODELED else 'owed'
        d, why = (MODELED if lid in MODELED else OWED)[lid]
        pub.append(dict(id=lid, name=lid, kind='lever', status=st, direction=d, reason=why))
        if st == 'owed': owed.append(dict(invention='Oil refinery', partner=lid, direction=d, why_relevant=why, source='tests/all-things/levers.json'))
# remaining catalog, knob, pick, material items counted by parent group
rest = {}
for it in items:
    if it['kind'] not in ('dossier', 'candidate') and it['id'] not in CAT_OWED:
        k = (it['kind'], it['private']); rest[k] = rest.get(k, 0) + 1
def w(p, rows):
    with open(p, 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys)); wr.writeheader; wr.writerows(rows)
w('combination-screen.csv', pub); w('private/combination-screen-private.csv', priv)
w('COMBOS-OWED.csv', owed); w('private/COMBOS-OWED-PRIVATE.csv', powed)
summ = dict(modeled=sum(r['status']=='modeled' for r in pub+priv), owed=len(owed), owed_private=len(powed),
            out=sum(r['status']=='out' for r in pub+priv), other_items_keyword_screened={f"{a}{'-private' if b=='yes' else ''}": n for (a,b), n in rest.items})
json.dump(summ, open('combos_summary.json', 'w'), indent=1); print(summ)
