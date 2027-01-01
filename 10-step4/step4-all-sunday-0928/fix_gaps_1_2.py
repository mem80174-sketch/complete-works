#!/usr/bin/env python3
"""Fix Gap 1 (words-log accounting day 1 through , deduplicated,  sealed S-A uses)
and Gap 2 (content-based subject tagging of previously zero-score technical items, separating
pure process/chat items with explicit reasons)."""
import os, sys, json, re, shutil, collections
import numpy as np

os.umask(0o077)
sys.path.insert(0, 'repo-path/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import step4_loader as L

# 1. Back up before editing
for fn in ['catalog-meta-PRIVATE.json', 'catalog-arrays.npz', 'message-map-PRIVATE.json']:
    bak = fn + '.before-gaps12-fix'
    if not os.path.exists(bak):
        shutil.copy2(fn, bak)

meta = json.load(open('catalog-meta-PRIVATE.json'))
arr = np.load('catalog-arrays.npz')
X = arr['X'].copy.astype(np.float64)
ispriv = arr['ispriv'].copy.astype(bool)
ispub = arr['ispub'].copy.astype(bool)
neg0 = arr['neg0'].copy
mm = json.load(open('message-map-PRIVATE.json'))

TAGS = ['make','thin','light','electron','heat','energy','compute','security','sense','bio','mobility','structure','mats','space','path']
TIDX = {t: i for i, t in enumerate(TAGS)}

def vec(*tags):
    v = np.zeros(15, dtype=np.float64)
    for t in tags:
        v[TIDX[t]] = 1.0
    return v

ids = meta['ids']
desc = meta['desc']
origin = meta['origin']
new_kind = meta['new_kind']
new_priv = meta['new_priv']

before_zero = int((X.sum(1) == 0).sum)
print(f"Before fix: catalog={len(ids)}, zero_tag={before_zero}, msg_map={len(mm)}")

# ---- GAP 1: Deduplicate exact duplicate entries in message-map & add .. ----
# First check if any exact duplicates exist in existing mm
seen_exact = set
dedup_mm = []
removed_existing_dups = 0
for r in mm:
    key = (r['message_id'], r['txt'].strip)
    if key in seen_exact:
        removed_existing_dups += 1
        continue
    seen_exact.add(key)
    dedup_mm.append(r)
mm = dedup_mm
print(f"Removed {removed_existing_dups} exact duplicate(s) from prior message-map")

# Load latest words log through 
M_all = L.load
by_id = {}
dup_t7810u_skipped = 0
for m in M_all:
    mid = m['id']
    if mid in ('','','','',''):
        if mid in by_id:
            if by_id[mid]['txt'].strip == m['txt'].strip:
                dup_t7810u_skipped += 1
            continue
        by_id[mid] = m

print(f"Loaded Sunday late messages: {sorted(by_id.keys)}, exact dup skipped={dup_t7810u_skipped}")

existing_mids = {r['message_id'] for r in mm}
idx_7497 = ids.index('MSG--CARD')
idx_7504 = ids.index('MSG--CARD')

# Add SUN-SA-USES-7814 (the own sealed antimatter uses from )
sa_knob_id = 'SUN-SA-USES-7814'
if sa_knob_id not in ids:
    sa_txt = by_id['']['txt']
    ids.append(sa_knob_id)
    desc.append(f"SEALED S-A antimatter uses by project (, supersedes optional CONV-C1): {sa_txt}")
    origin.append(f" {by_id[''].get('date','2026-12-20 10:40 PT')}")
    new_kind.append('sunday the sealed item ( S-A antimatter uses)')
    new_priv.append(True)
    sa_v = vec('sense','thin','mats','energy','space','electron','bio','make')
    X = np.vstack([X, sa_v.reshape(1, 15)])
    ispriv = np.concatenate([ispriv, np.array([True])])
    ispub = np.concatenate([ispub, np.array([False])])
sa_idx = ids.index(sa_knob_id)

# Append .. to message-map once each
sunday_map_specs = [
    ('', 'idea/instruction',
     'cited by catalog item id (triggers inclusion of 50 app/packet knobs + MSG--CARD + MSG--CARD; willdepue link kept only as shared link, not in Step 4 or any draft)',
     [idx_7497, idx_7504], False),
    ('', 'chat or question-only',
     'chat rule (confirms willdepue link is shared link only, not an idea)',
     [], False),
    ('', 'chat or question-only',
     'process request (asked for open problem list to solve the owner)',
     [], False),
    ('', 'chat or question-only',
     'question/memory refresh on sealed item S-A antimatter (private)',
     [], True),
    ('', 'idea/instruction',
     'added as its own sealed the knob SUN-SA-USES-7814 (project own uses for sealed antimatter item S-A; supersedes optional CONV-C1)',
     [sa_idx], True),
]
for mid, cls, how, items, priv in sunday_map_specs:
    if mid not in existing_mids and mid in by_id:
        mm.append(dict(
            seq=len(mm)+1,
            message_id=mid,
            date=by_id[mid].get('date','2026-12-20'),
            cls=cls,
            how=how,
            items=items,
            private=priv,
            txt=by_id[mid]['txt']
        ))

# Renumber seq 1..N
for idx_m, r in enumerate(mm):
    r['seq'] = idx_m + 1

# ---- GAP 2: Content-based subject tagging of previously zero-score technical items ----
# Map FILED-APP knobs by short code so INV438..448 and EN-APP_* inherit their exact application tags
app_tag_map = {}
for i, iid in enumerate(ids):
    if iid.startswith('FILED-APP-'):
        # Extract code like PPA-1, PPA-FS-B, PN-8A, PPA-20C, etc.
        m_code = re.match(r'FILED-APP-((?:PPA-FS-[A-G]|PPA-\d+[A-Z]?|PN-\d+[A-Z0-9]*))-', iid)
        if m_code:
            app_tag_map[m_code.group(1)] = X[i].copy

# Explicit content-based tags for technical non-source-catalog base/Sunday items that had 0 tags
MANUAL_TECH_TAGS = {
    'INV020': ('make','structure','mats'),
    'INV-020': ('make','structure','mats'),
    'INV044': ('make','structure'),
    'INV-044': ('make','structure'),
    'INV337': ('light','thin','mats','structure'),
    'INV356': ('heat','path','structure','energy'),
    'INV-356': ('heat','path','structure','energy'),
    'INV423': ('make','mobility','path','bio'),
    'INV425': ('mobility','structure','energy'),
    'INV428': ('mobility','energy','structure'),
    'INV449': ('structure','path','make','sense'),
    'MAT2': ('mats','thin','structure'),
    'MAT3': ('mats','make','structure'),
    'MAT4': ('mats','make','structure'),
    'MAT5': ('mats','thin','structure'),
    'MAT6': ('mats','thin','structure'),
    'MAT11': ('mats','make','structure'),
    'PICK200': ('structure','make','mobility'),
    'HFANSTICKFTO1': ('mobility','structure','energy'),
    'HWTNATION1': ('bio','structure','path'),
    'HQUBITSHOW1': ('compute','electron','security'),
    'HQUBITCIV1': ('compute','electron','security'),
    'HENG-NECK1': ('mobility','structure','heat','energy','path'),
    'HENG-MOVE-T1504U1': ('mobility','structure','energy','make'),
    'HENG-MOVE-T1765U1': ('mobility','structure','make','path'),
    'HENG-TWOWAY-STEPS1': ('mobility','energy','path','compute'),
    'HQ-ELEVATORTOP1': ('mobility','structure','path'),
    'HCRYSTAL-ORBWRAP-T4502U1': ('electron','energy','structure','mats'),
    'HVORTEX-SOLIDS-T4547U1': ('mats','electron','path','make'),
    'HMISTWIND-T4559U1': ('path','sense','energy','heat'),
    'HSTEP7-T4562U1': ('compute','sense'),
    'HCOUNTER-T4570U1': ('path','energy','electron','mobility'),
    'HNIGHTANTI-T4584U1': ('space','electron','sense'),
    'HDEC21-T4589U1': ('space','sense','energy'),
    'PUB-DECAYMOD-BASE1': ('space','sense','energy'),
    'HHELIX-INV-T4604U1': ('structure','path','bio','make'),
    'HHEMI-T4605U1': ('space','mobility','path','energy'),
    'HTIMING-T4614U1': ('space','sense','energy'),
    'HDBLHELIX-REAL-T4613U1': ('structure','path','bio','make'),
    'HCOSMIC-T4625U1': ('space','electron','compute','sense'),
    'HDENT-R2-T4634U1': ('compute','sense'),
    'HNEGATIVES-T4636U1': ('electron','energy','path'),
    'HAMPFB-T4651U1': ('electron','sense','compute','energy'),
    'HTIMING-T4653U1': ('space','sense','energy'),
    'PUB-NEOM': ('structure','energy','mobility'),
    'PUB-LEANRH': ('compute','space'),
    'PUB-PDAVINCI-HELIX1': ('structure','path','make'),
    'PUB-PSCREW1': ('structure','make','mobility'),
    'PUB-PSPROCKET1': ('structure','make','mobility'),
    'SUN-TIERS-7805': ('make','structure','mats','energy','compute'),
}

# Pure process / governance / filing rules among base items (remain zero technical score, listed separately with reason)
PROCESS_BASE_REASONS = {
    'ACC5': 'pure deployment/access category (public facilities) with no technical mechanism',
    'ACC7': 'pure deployment/access category (public research) with no technical mechanism',
    'HCMPORDER1': 'pure formatting/ordering rule (tiers ordered C then M then P)',
    'HOPTIONS1': 'pure process instruction (always give options)',
    'HTIERGRADE1': 'pure grading rule (C < M < P)',
    'HGPFEE1': 'pure economic/policy rule (national garbage fee)',
    'HWTCOST1': 'pure financial/project-planning rule (costs, timelines, profits)',
    'HWTPHASE1': 'pure business phasing rule (phase 1 that pays first)',
    'HWTBETTER1': 'pure comparison instruction (v2 vs v1)',
    'H2PUBLIC1': 'pure legal/date record note (public prior art date check)',
    'HTIERS1': 'pure option-sorting process rule',
    'HCROSS2': 'pure Step 4 meta-process instruction (run-all two-way cross)',
    'HGPUFILE1': 'pure filing authorization rule (file only when inventor says go)',
    'HGPUSECR1': 'pure secrecy/classification governance rule',
    'HGPUMILRDY1': 'pure filing-readiness governance rule for military items',
    'HOPTLIC1': 'pure licensing/sales business rule',
    'HFILEDALL1': 'pure Step 4 scope instruction (include filed items)',
    'HBTABLE': 'pure filing-checklist table request',
    'HDEC86': 'pure decision-logging record',
    'CHOICE--4': 'optional design process-tool suggestion (sheet-count checker, unpicked)',
    'STAND-AUTO-NEXT': 'pure card-workflow process rule (auto-advance finished cards)',
    'MSG--CARD': 'short card confirmation ("Both please") without standalone technical mechanism text',
}

# High-precision technical subject patterns for previously zero-tag source-catalog message knobs
# Carefully avoids conversational false positives ("po box", "bot tier", "health issues", "stack up")
HIGH_PREC_TECH = {
    'make': r'\b(cnc|extrud\w*|sinter\w*|lathe|milling|prototyp\w*|machin(?:ed|ing)|inject(?:ion)?\s+mold|3d\s+print\w*|fabricat\w*|tooling)\b',
    'thin': r'\b(fold(?:ing|able)\s+screen|membrane|wafer|hexcomb|honeycomb|perforat\w*|swiss[\s-]cheese|monolayer|micron|nanometer|sub[\s-]micron|foil\s+layer)\b',
    'light': r'\b(display\s+panel|folding\s+screen|hologra\w*|lens(?:es)?|mirror\w*|reflector\w*|refract\w*|oled|lcd|visor|infrared|ultraviolet|wavelength|optical|photonic|spectr\w*|projector|projection)\b',
    'electron': r'\b(quantum|qubit\w*|antimatter|positron\w*|neutron\w*|proton\w*|atomic|nuclear|isotope\w*|radioactiv\w*|decay\s+heat|muon\w*|neutrino\w*|chirality|entangl\w*|superposition|capacitor\w*|inductor\w*|resistor\w*|diode\w*|transistor\w*|transformer\w*|inverter\w*|rectifier\w*|solenoid\w*|rf\s+beam|microwave|antenna\w*|electromagnet\w*|static\s+charge|high[\s-]voltage)\b',
    'heat': r'\b(steam|vapor|boiler\w*|condenser\w*|evaporator\w*|cryo\w*|temperature|too\s+hot|overheat\w*|thermal|insulat\w*|mli\s+jacket|heat\s+sink|heat\s+exchanger|radiator\w*|furnace|combustion|exhaust\s+plume|entropy|sub[\s-]zero|liquid\s+nitrogen|liquid\s+helium)\b',
    'energy': r'\b(generator\w*|turbine\w*|alternator\w*|dynamo\w*|engine\w*|motor\w*|thruster\w*|propellant\w*|torque|rpm|piston\w*|crankshaft|flywheel\w*|pendulum|gravity\s+mov\w*|kinetic|harvest\w*|recapture|regenerat\w*|megawatt|gigawatt|kilowatt|wattage|voltage|amperage|joule\w*|micro[\s-]grid|substation)\b',
    'compute': r'\b(algorithm\w*|neural\s+net\w*|simulat\w*|bandwidth|throughput|latency|firmware|microcontroller|fpga|asic|transistor|cache|bus\s+width|interconnect|clock\s+speed|feedback\s+loop|amplifier|barkhausen|console|handheld|haptic\w*|vr\s+headset)\b',
    'security': r'\b(encrypt\w*|decrypt\w*|zero[\s-]trust|firewall|sandbox\w*|tamper[\s-]evident|interlock\w*|fail[\s-]safe|watchdog|vault\s+bridge|shutter\w*|body\s+armor|ballistic|stealth|decoy)\b',
    'sense': r'\b(lidar|ultrasonic|acoustic\w*|vibrat\w*|oscillat\w*|resonat\w*|seismic|barometer|thermometer|pressure\s+gauge|telemetry|gyroscope|accelerometer|imu|calibrat\w*|diagnos\w*|hurricane|tornado|storm\s+surge|atmosphere|cloud\s+layer)\b',
    'bio': r'\b(desalinat\w*|purif\w*|oxygen|breathable|hydroponic\w*|aquaponic\w*|buoy\w*|coastal|ocean\s+floor|seawater|subsea|marine|regolith|fertiliz\w*|compost\w*|disaster\s+relief|drought\s+relief)\b',
    'mobility': r'\b(ball\s+bearing\w*|bearing\w*|rotor\w*|stator\w*|gearbox|sprocket\w*|pulley\w*|camshaft|swivel|actuator\w*|servo\w*|drone\w*|uav|aircraft|helicopter|rocket\w*|capsule\w*|parachute\w*|thruster\w*|nozzle\w*|valve\w*|pump[\s-]free|compressor\w*|piston\w*|submarine|vessel|hull|keel|hovercraft|elevator|rail\s+track)\b',
    'structure': r'\b(dome\w*|truss\w*|arch\w*|baffle\w*|damper\w*|riser\w*|manifold\w*|header\s+pipe|anchor\w*|tether\w*|gasket\w*|o[\s-]ring|bolt\w*|screw\s+thread|reverse\s+thread|double[\s-]helix|helix|spiral\s+stair|rebar|concrete|bulkhead|enclosure|pressure\s+vessel|vacuum\s+chamber|compression\s+chamber|armor\s+plate)\b',
    'mats': r'\b(diamond|silicon|graphene|carbon\s+fiber|tungsten|titanium|steel|aluminum|copper|gold|lead\s+to\s+gold|iron|nickel|lithium|cobalt|kevlar|aerogel|regolith|getter|catalyst|ferrofluid|composite\w*|epoxy|silicone|elastomer|lubricant|cryogel|pykrete|superconductor)\b',
    'space': r'\b(lunar|moon\s+hub|sun\s+ring|orbital|leo\b|geo\b|lagrange|l1\s+point|asteroid\w*|comet\w*|meteor\w*|cosmic\s+ray\w*|microgravity|zero[\s-]g|re[\s-]entry|spacecraft|constellation|heliomesh|sunreach|solstice|solar\s+sail|space\s+tug)\b',
    'path': r'\b(conduit\w*|ductwork|manifold\w*|header\w*|riser\w*|valve\w*|inlet|outlet|intake|exhaust|counter[\s-]flow|vortex|swirl|multi[\s-]loop|choke|neck\s+wear|nozzle\w*|pipeline|cableway|busbar|waveguide)\b',
}

retagged_base = []
retagged_words = []
retagged_sunday = []
still_zero_reasons = {}

for i in range(len(ids)):
    if X[i].sum > 0:
        continue
    iid = ids[i]
    d = desc[i]
    # 1. Filed app pointers INV438..448 or EN-APP_*
    matched_app = None
    if iid.startswith('EN-APP_'):
        code = iid.replace('EN-APP_', '')
        if code in app_tag_map:
            matched_app = code
    elif iid.startswith('INV4') and 'FILED APPLICATION' in d:
        m_c = re.search(r'FILED APPLICATION\s+(PPA-FS-[A-G]|PPA-\d+[A-Z]?|PN-\d+[A-Z0-9]*)', d)
        if m_c and m_c.group(1) in app_tag_map:
            matched_app = m_c.group(1)
    if matched_app:
        X[i] = app_tag_map[matched_app]
        retagged_base.append((iid, f"inherited from FILED-APP-{matched_app}"))
        continue
    # 2. Manual technical base/Sunday items
    if iid in MANUAL_TECH_TAGS:
        X[i] = vec(*MANUAL_TECH_TAGS[iid])
        if iid.startswith('SUN-'):
            retagged_sunday.append((iid, ','.join(MANUAL_TECH_TAGS[iid])))
        else:
            retagged_base.append((iid, ','.join(MANUAL_TECH_TAGS[iid])))
        continue
    # 3. Pure process base rules
    if iid in PROCESS_BASE_REASONS:
        still_zero_reasons[iid] = PROCESS_BASE_REASONS[iid]
        continue
    # 4. source-catalog message knobs: high-precision technical tagger
    s = d.lower
    hits = [t for t, pat in HIGH_PREC_TECH.items if re.search(pat, s)]
    if hits:
        X[i] = vec(*hits)
        retagged_words.append((iid, ','.join(hits)))
    else:
        still_zero_reasons[iid] = 'pure process, workflow, status, or conversational message with no standalone technical mechanism'

after_zero = int((X.sum(1) == 0).sum)
total_retagged = len(retagged_base) + len(retagged_sunday) + len(retagged_words)
print(f"After fix: catalog={len(ids)}, zero_tag={after_zero}")
print(f"Previously zero-score technical items now tagged: {total_retagged}")
print(f"  - base technical/pointer/material/engine items: {len(retagged_base)}")
print(f"  - Sunday technical items: {len(retagged_sunday)}")
print(f"  - words-log technical message knobs: {len(retagged_words)}")
print(f"Remaining zero-score process/chat items (listed separately): {len(still_zero_reasons)}")

# Save updated arrays, meta, message-map, and gap-fix audit JSON
meta['ids'] = ids
meta['desc'] = desc
meta['origin'] = origin
meta['new_kind'] = new_kind
meta['new_priv'] = new_priv
meta['still_zero_reasons'] = still_zero_reasons
meta['gap2_retagged_summary'] = dict(
    before_zero=before_zero,
    after_zero=after_zero,
    retagged_total=total_retagged,
    retagged_base=len(retagged_base),
    retagged_sunday=len(retagged_sunday),
    retagged_words=len(retagged_words),
    retagged_base_ids=[x[0] for x in retagged_base],
    retagged_sunday_ids=[x[0] for x in retagged_sunday],
)

np.savez('catalog-arrays.npz', X=X, ispriv=ispriv, ispub=ispub, neg0=neg0)
json.dump(meta, open('catalog-meta-PRIVATE.json', 'w'))
json.dump(mm, open('message-map-PRIVATE.json', 'w'))
json.dump(dict(
    retagged_base=retagged_base,
    retagged_sunday=retagged_sunday,
    retagged_words_count=len(retagged_words),
    retagged_words_sample=retagged_words[:40],
    still_zero_count=len(still_zero_reasons),
    still_zero_base={k: v for k, v in still_zero_reasons.items if not k.startswith('MSG-') or k == 'MSG--CARD'},
), open('GAP12-FIX-AUDIT-PRIVATE.json', 'w'), indent=1)
print("Saved updated catalog, arrays, message-map, and GAP12-FIX-AUDIT-PRIVATE.json")
