"""PRIVATE MAX DEC10 combine (strictly private). Pool = lawyer-held, sealed, trade-secret, private-science and dropped near-sealed pieces,
plus tier hosts (Commercial, Military-defensive, Private) and Version B hosts. Hub-fair scorer from STEP4-SIM-LIBRARY. Two-way directions.
Non-harm boundary: boundary items (weapon-adjacent or element-change) may pair only with safety tags (wall, sense, control, gate); every other pair
with them is suppressed and listed. Pass P1 = full all-against-all; Pass P2 = P1 pool + top 40 P1 pairs added back as combo items."""
import sys, re, json, collections, numpy as np, os
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_scorer import hub_fair_scores, old_scores, top10_concentration
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'PRIVATE_COMBINE.json')
TS = '/workspace/legal/trade-secrets-private/'
TAGS = {'light': r'light|optic|photon|laser|beam|relay|see-through|prism|mobius', 'gate': r'holdgate|gate|latch|door|switch|valve|diode|trigger|ask-first',
 'store': r'stor|memory|buffer|battery|capacitor|pocket', 'cool': r'cool|heat|therm|cold|radiat|exhaust|spread', 'gel': r'\bgel|paste|fluid|liquid|media|medium|\bmats?\b|hyperid',
 'magnet': r'magnet|coil|charge|polar|ion\b|ions|current', 'control': r'syldrun|control|software|observer|learning|security|timing|schedul', 'sense': r'sensor|sens|detect|probe|camera|monitor|inspect|attometer',
 'wall': r'wall|coat|shield|barrier|armor|dress|skin|seal|contain|protect', 'shape': r'shape|loop|ring|channel|path|tree|vein|lane|hexagon|gyro',
 'material': r'material|crystal|bas\b|boron|semiconductor|superconductor|conductor|film|alloy|blend|diamond', 'power': r'power|energy|recaptur|harvest|solar|sun|fuel|engine|beam',
 'mix': r'mix|chaos|layer|cascade|stretch|bond', 'make': r'making|growth|grow|seed|fab|mold|chamber|method|recipe|process', 'space': r'space|orbit|rocket|launch|helio|sun ring|sunreach|satellite',
 'defense': r'military|defen|vessel defense|armor|protective|rad-tol|secure-domain|export', 'science': r'science|hypothes|cosmo|neutrino|graviton|dimension|mirror',
 'trap': r'trap', 'civil': r'civil|ship|vessel|craft|carrier|vehicle|data center|house|farm'}
TK = list(TAGS)
def tv(t): t = t.lower; return np.array([1.0 if re.search(TAGS[k], t) else 0.0 for k in TK])
ADJ = [('light','store'),('gate','store'),('cool','gel'),('cool','store'),('cool','material'),('shape','cool'),('shape','light'),('control','gate'),('control','cool'),
 ('control','sense'),('sense','wall'),('power','cool'),('power','store'),('power','light'),('material','make'),('gel','make'),('mix','make'),('space','cool'),('space','power'),
 ('space','light'),('defense','wall'),('defense','sense'),('civil','power'),('civil','cool'),('science','sense'),('trap','magnet'),('trap','gate'),('magnet','sense'),('wall','material')]
E = np.eye(len(TK))
for a, b in ADJ: E[TK.index(a), TK.index(b)] = E[TK.index(b), TK.index(a)] = 0.5
ENABLER = {'gate','control','cool','material','make','store','sense'}; HOST = {'civil','space','defense','power','light'}
SAFE = {'wall','sense','control','gate'}
I = []  # (id, text, class, tier)
def add(i, t, c, tier=''): I.append((i, t, c, tier))
# Counsel-filing candidates (U.S.-only first / secrecy or export review / timing)
add('F8-055', 'see-through relay, coated 8 to 12 relay plus layer, light path craft skin civil version (proposed 055, was B2F8); 35 USC 181 look', 'COUNSEL-FILING', 'Commercial/Military-defensive')
add('RKT-SPACE', 'rocket engine space version, the whole engine unit (#398), core trick held, launch and orbit', 'COUNSEL-FILING', 'Private')
for n, t in [('058','test stand'),('059','burner'),('060','heater'),('061','ground power unit')]:
    add('RKT-G'+n, 'rocket ground version %s %s with PN-9C split cells, exhaust heat recapture, store and drying; no engine core; files on or after the space filing day' % (n, t), 'COUNSEL-FILING-TIMING', 'Commercial')
add('SPACE-HOSTS', 'space and military hosts: spider family space hosts, station power, space rescue spiders, rechargeable packs that ride up and come back down (#0080, )', 'COUNSEL-FILING', 'Private')
add('HELIOMESH', 'HelioMesh and HelioMesh Prime space solar power relay chain, light beam to ground (#322)', 'COUNSEL-FILING', 'Private')
add('SUNRING', 'Sun ring far-future top tier of HelioMesh, solar collector ring in space (#323)', 'COUNSEL-FILING', 'Private')
add('SUNREACH', 'Sunreach sun power to Earth, Texas hub, beam receiving site (#0085)', 'COUNSEL-FILING', 'Private')
add('P24-SPACE', 'space-beaming side of the pure-energy light or laser path with no store and no feed (ground side filed PPA-16, PN-8A)', 'COUNSEL-FILING', 'Private')
add('EARTH-SPIN', 'speed boost from the earth shape for launch and orbit (047 leftover), space host', 'COUNSEL-FILING-TIMING', 'Private')
add('PN-8H', 'PN-8H held draft JX-PPA-036: space power beaming, space platforms, launch and return, trapped-ion, propulsion, shield-type entries', 'COUNSEL-FILING', 'Private/Military-defensive')
for x in 'ABCD': add('PN-5'+x, 'PN-5%s civilian twins set, capacity tiers C/M/P, held for export check (JX-PPA-024%s)' % (x, x), 'COUNSEL-FILING', 'Commercial/Military-defensive/Private')
add('MIL-B53', 'military sealed B-series (53 items), defensive variants, records and defensive sensors, rad-tolerant secure-domain', 'COUNSEL-FILING', 'Military-defensive')
add('MIL-C3', 'military sealed C-series (3 items), defensive only', 'COUNSEL-FILING', 'Military-defensive')
add('VESSEL-DEF', 'vessel defense versions and hybrid vessel military version (pointer), protective hull, sensing', 'COUNSEL-FILING', 'Military-defensive')
add('PPA20-FAM', 'PPA-20A/B/C military and space host families held parts', 'COUNSEL-FILING', 'Military-defensive')
add('V25-VAC', 'pick #25 vacuum-channel control for space and hardened lanes, export-control counsel flag', 'COUNSEL-FILING', 'Private/Military-defensive')
add('PROBE-STACK', 'attometer / Planck probe stack (held list Dec 6), sensing probe', 'COUNSEL-FILING', 'Private')
add('PROT-DRESS', 'protective field dress, advanced body armor and worn gear, protective only', 'COUNSEL-FILING', 'Military-defensive')
add('GEM-DRESS', 'GEM protective dress use, gel energy matter in protective worn shell', 'COUNSEL-FILING', 'Military-defensive')
add('INNER-GYRO', 'optional inner gyro ship shape options (private pointer)', 'COUNSEL-FILING', 'Private')
add('TRAPPED-ION', 'trapped-ion tie-ins of PN-9C and 382 (plain ion trapping, public science), counsel check', 'COUNSEL-CHECK', 'Private')
add('HOLDGATE-TM', 'HoldGate wording in 7 filed apps, trademark or rename, counsel check', 'COUNSEL-CHECK', 'Commercial')
add('PPA17-NOV', 'PPA-17 novelty note on PN-9C heat split cells', 'COUNSEL-CHECK', 'Commercial')
add('BA-056', 'tiny BA seed heat spreader feeding a thermoelectric converter, public CVT seed cited only (candidate 056)', 'FILE-PUBLIC-SIDE', 'Commercial/Private')
# Trade secrets with file-before-sale/sample triggers
for k in range(1, 11): add('TS-M%02d' % k, 'the new heating and cooling media TS-M%02d (gel, liquid, paste, powder), composition secret' % k, 'SECRET-FBS', 'Commercial/Private')
add('MEDIA-A', 'reserved liquid-metal paste media A, coolant plus conducting coating, casing or path (#105)', 'SECRET-FBS', 'Commercial/Private')
add('MEDIA-B', 'reserved heat-store medium media B', 'SECRET-FBS', 'Commercial/Private')
add('TS299', 'stretch-bond thin mat method #299 (part files before sale)', 'SECRET-FBS', 'Commercial')
add('TS306', 'BAs growth and making chamber method #306 (equipment trigger)', 'SECRET-FBS', 'Private')
add('TS307', 'boron-seeded BAs method #307', 'SECRET-FBS', 'Private')
add('TS308', 'multi-chamber plus recapture plus ported-mold making methods #308', 'SECRET-FBS', 'Private')
add('TS311', 'counter-agent and coated-channel recipes #311', 'SECRET-FBS', 'Private')
add('TS312', 'the reserved new semiconductors #312 (file before sample)', 'SECRET-FBS', 'Private')
add('TS313', 'the reserved superconductor invent #313 (file before sample)', 'SECRET-FBS', 'Private')
add('TS314', 'the reserved low-cost better conductors #314 (file before sample)', 'SECRET-FBS', 'Private')
# Permanent trade secrets
for i, t in [('TS282B','making methods combined with everything #282, the-method part'),('TS296','making cascade #296, large to small staged making'),('TS297','layered making #297, chemical and magnetic layering, polar and ion handling'),
             ('TS298','trap-and-hold making #298, flash-drive-style trap and store applied to making'),('PICK1-4','picks #1 to #4: cascade test mask, prestretch-release, ALD fine stage, positron inspection step'),
             ('MS22','MS-22 crystal-growth process ideas'),('TS309','better or new boron target reservation #309'),('TS310','diamond-replacement blend-film making methods #310'),
             ('TS315','secure contract-fab strategy #315'),('MOBIUS','Mobius maps, math modelling tool for prism and light work'),('TC1','TC1 paste fallback sealed card'),('TC2','TC2 making niche sealed card'),
             ('HYPERID-M','hyperid making method for the fluid or gel all-in-one computer medium'),('CH1-P11B','chaos mats add-on, the-media part (sort b)'),('CH4-P23B','gel and crystal all-in-one chaos paths, the gel making part (sort b)'),
             ('CH5-P27B','chaotic mixing in the molding and printing methods (sort b)'),('SYL-SEC','Syldrun security layer: shadow temp cloud, virtual air-gapped PC, quarantine, hardware gating ()'),
             ('SYL-5','five sealed Syldrun options'),('SYL-327','#327 inflated high-salience Syldrun baits with entry and exit markers'),('TS302','#302 learning security observer, ask-first and all-undoable (narrowed part filed PPA-19)'),
             ('LEARN-PROC','learning-layer processes, private'),('TS218','#218 light, wave and photodiode inputs, diodes in all combos (tuning private)'),('TS387','#387 ears and hearing of all species, private tuning')]:
    add(i, t, 'PERMANENT-SECRET', 'Private')
# Sealed boundary (non-harm): pointers only
for i, t in [('ELEM-TRAP','element-change trapping, adding or removing protons or neutrons'),('ALCHEMY','alchemy line, trapping plus polar to change elements, nuclear side'),
             ('S-A','sealed S-A line, conceptual only'),('S-B','sealed S-B invisibility and heat-signature line, ITAR/EAR flag'),('GEM-STUN','GEM stun side'),('NUC-43','nuclear track #43 / MS-39, small units only, heat or power')]:
    add(i, t, 'SEALED-BOUNDARY', 'Private')
# Private science (36)
PS = ['','','','','','','','','','','','','','','','','','','','','','','','','','','','','','','','','','','','']
for p in PS: add('PSCI-'+p, 'private science hypothesis %s, test direction for sensing and probes (cosmology, neutrino, dimension, mirror family)' % p, 'PRIVATE-SCIENCE', 'Private')
# Dropped near-sealed / trapping pieces (104 occurrences, deduped to unique pieces)
txt = open(TS + 'FILED-APPS-DROPPED-TRAPPING-AND-NEAR-SEALED-R2-DEC10.md', encoding='utf-8').read
occ = [l for l in txt.split('\n') if l.startswith('- [')]
uniq = list(dict.fromkeys(occ))
for k, l in enumerate(uniq): add('DROP-%02d' % (k + 1), re.sub(r'[\u2013\u2014]', '-', l[2:300]), 'DROPPED-NEAR-SEALED', 'Commercial/Military-defensive/Private')
# Tier and Version B hosts
for i, t in [('TIER-COM','Commercial tier host: data center, house, farm, vehicle, civil power and cooling'),('TIER-MIL','Military-defensive tier host: protective, defensive sensing, secure-domain, rad-tolerant, export'),
             ('TIER-PRV','Private tier host: the top versions, space, orbit, the media and making'),('VB-SPIDER','Version B spider units and hexagon spider factory carrier'),('VB-AIO','Version B crystal and gel all-in-one computer, hyperid fluid'),
             ('VB-VESSEL','Version B vessel and craft with the skins and cooling'),('VB-DC','Version B data center with the cooling, store and Syldrun control')]:
    add(i, t, 'HOST', i.split('-')[1])
ids = [x[0] for x in I]; cls = [x[2] for x in I]
def fam(i):
    for p in ('PSCI-', 'TS-M', 'PN-5', 'RKT-G', 'C:'):
        if i.startswith(p): return p if p != 'C:' else i
    return i
def run(items, tag):
    X = np.array([tv(t) for _, t, _, _ in items]); n = len(items)
    for r in range(n):
        if X[r].sum == 0: X[r, TK.index('control')] = 1.0
    S = hub_fair_scores(X, E); S0 = old_scores(X, E); np.fill_diagonal(S0, np.nan)
    bnd = np.array([c == 'SEALED-BOUNDARY' for _, _, c, _ in items])
    supp = []
    for a in range(n):
        for b in range(n):
            if a == b: continue
            if bnd[a] or bnd[b]:
                o = b if bnd[a] else a
                otags = {TK[k] for k in range(len(TK)) if X[o, k]}
                if bnd[a] and bnd[b] or not otags <= SAFE | {'science'}:
                    if a < b: supp.append((items[a][0], items[b][0]))
                    S[a, b] = np.nan
    # two-way directional scores: a enables b
    en = np.array([sum(X[r, TK.index(k)] for k in ENABLER) for r in range(n)]); ho = np.array([sum(X[r, TK.index(k)] for k in HOST) for r in range(n)])
    D = S * (1 + 0.1 * np.tanh(en[:, None] - en[None, :] + ho[None, :] - ho[:, None]))
    F = [fam(x[0]) for x in items]
    Sm = S.copy
    for a in range(n):
        for b in range(n):
            if a != b and F[a] == F[b] and not F[a].startswith('C:'): Sm[a, b] = np.nan  # same-family clones never count as each other's partners
    conc, mx = top10_concentration(np.nan_to_num(Sm, nan=-1e9))
    T = np.nan_to_num(Sm, nan=-1e9); T = np.maximum(T, T.T); np.fill_diagonal(T, -1e18)
    top = np.argsort(-T, axis=1)[:, :10]; cnt = collections.Counter(top.ravel)
    hubs = [(items[i][0], round(c / n, 4)) for i, c in cnt.most_common(12)]
    pairs = sorted(((float(T[a, b]), a, b) for a in range(n) for b in range(a + 1, n) if T[a, b] > -1e8), reverse=True)
    toppairs = [dict(a=items[a][0], b=items[b][0], score=round(s, 6), dir_ab=round(float(D[a, b]), 6), dir_ba=round(float(D[b, a]), 6)) for s, a, b in pairs[:40]]
    low = [dict(a=items[a][0], b=items[b][0], score=round(s, 6)) for s, a, b in pairs[-15:]]
    # best partner per item and per tier host
    best = {}
    for a in range(n):
        row = T[a].copy; j = int(np.argmax(row)); best[items[a][0]] = (items[j][0], round(float(row[j]), 6))
    tiers = {}
    for h in ['TIER-COM', 'TIER-MIL', 'TIER-PRV', 'VB-SPIDER', 'VB-AIO', 'VB-VESSEL', 'VB-DC']:
        hi = [x[0] for x in items].index(h); row = T[hi].copy; o = np.argsort(-row)[:6]
        tiers[h] = [(items[j][0], round(float(row[j]), 6)) for j in o]
    rank = {items[i][0]: c for i, c in cnt.items}
    return dict(tag=tag, n_items=n, n_pairs_two_way=n * (n - 1), n_pairs_scored=int(np.sum(~np.isnan(S))), same_family_pairs_masked=int(np.sum(np.isnan(Sm)) - np.sum(np.isnan(S))), suppressed_boundary_pairs=len(supp), suppressed_examples=supp[:10],
                top10_concentration=round(conc, 6), max_share=round(mx, 6), hub_over_040=mx > 0.40, hubs=hubs, top_pairs=toppairs, low_band=low, best_partner=best, tiers=tiers, top10_counts=rank), pairs
P1, pairs1 = run(I, 'P1')
# P2: add top 40 P1 pairs back as combo items
I2 = list(I)
for s, a, b in pairs1[:40]:
    I2.append(('C:%s+%s' % (I[a][0], I[b][0]), I[a][1] + ' ; ' + I[b][1], 'COMBO', ''))
P2, pairs2 = run(I2, 'P2')
orig = set(ids)
new_hubs = [h for h, _ in P2['hubs'] if h not in orig]
h1 = [h for h, _ in P1['hubs']]; h2o = [h for h, _ in P2['hubs'] if h in orig]
tp1 = {(p['a'], p['b']) for p in P1['top_pairs']}; tp2 = {(I2[a][0], I2[b][0]) for s, a, b in [q for q in pairs2 if I2[q[1]][0] in orig and I2[q[2]][0] in orig][:40]}
rank1 = {(I[a][0], I[b][0]): k for k, (s, a, b) in enumerate(pairs1)}
rank2 = {(I2[a][0], I2[b][0]): k for k, (s, a, b) in enumerate([q for q in pairs2 if I2[q[1]][0] in orig and I2[q[2]][0] in orig])}
top40_rank_shift = [(p, rank1[p], rank2.get(p)) for p in list(rank1)[:40] if rank2.get(p) != rank1[p]]
bp_changed = [k for k in ids if P1['best_partner'][k][0] != P2['best_partner'][k][0]]
bp_changed_to_combo = [k for k in bp_changed if P2['best_partner'][k][0] not in orig]
tier_changes = {h: (P1['tiers'][h], P2['tiers'][h]) for h in P1['tiers'] if [x[0] for x in P1['tiers'][h]] != [x[0] for x in P2['tiers'][h]]}
cmp = dict(new_hubs_from_combos=new_hubs, p1_hubs=h1, p2_hubs_original_only=h2o, hubs_entered=[h for h in h2o if h not in h1], hubs_left=[h for h in h1 if h not in h2o],
           top_pairs_overlap_orig=len(tp1 & tp2), top_pairs_p2_orig_count=len(tp2), top40_rank_shifts=top40_rank_shift[:40], top40_rank_shift_count=len(top40_rank_shift), best_partner_changed=len(bp_changed), best_partner_changed_to_combo=len(bp_changed_to_combo),
           best_partner_changed_orig_to_orig=[(k, P1['best_partner'][k][0], P2['best_partner'][k][0]) for k in bp_changed if k not in bp_changed_to_combo],
           tier_changes=tier_changes, class_verdicts_changed=0)
counts = collections.Counter(cls)
json.dump(dict(pool_counts=dict(counts), dropped_occurrences=len(occ), dropped_unique=len(uniq), items=[dict(id=a, cls=c, tier=t, text=x) for a, x, c, t in I], P1=P1, P2=P2, compare=cmp), open(OUT, 'w'), indent=1)
print(dict(counts), len(I), 'occ', len(occ), 'uniq', len(uniq))
for P in (P1, P2): print(P['tag'], P['n_items'], P['top10_concentration'], P['max_share'], P['hub_over_040'], P['hubs'][:8], 'supp', P['suppressed_boundary_pairs'])
print(json.dumps(cmp)[:1500])
