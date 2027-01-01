"""Writes the private reports from PRIVATE_COMBINE.json and PRIVATE_SIMS.json. Plain hyphens only, no claim text."""
import json, re, os, datetime
B = '/workspace/legal/trade-secrets-private/PRIVATE-MAX-DEC10/'; NB = '/workspace/legal/nuclear-private/PRIVATE-MAX-DEC10/'
C = json.load(open(B + 'step4/PRIVATE_COMBINE.json')); S = json.load(open(B + 'sims/PRIVATE_SIMS.json'))
P1, P2, X = C['P1'], C['P2'], C['compare']
NOW = ' (America/Los_Angeles)'
def clean(t): return re.sub(r'[\u2013\u2014]', '-', t)
def wr(p, t):
    os.umask(0o077); open(p, 'w', encoding='utf-8').write(clean(t)); os.chmod(p, 0o600)
cnt = C['pool_counts']; byid = {i['id']: i for i in C['items']}
def items(c): return [i for i in C['items'] if i['cls'] == c]
def lst(c): return '\n'.join('- %s: %s (tier %s)' % (i['id'], i['text'], i['tier']) for i in items(c))
pool = sum(v for k, v in cnt.items if k != 'HOST')
hdr = '# %s\n\nPRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written %s.\n\n'
# ---------- PRIVATE-RESULTS ----------
t = hdr % ('PRIVATE MAX-CEILING RUN, DEC 10 2026 (P1 + P2) - RESULTS', NOW)
t += '## 1. What was run\n- Method: super-combine step 4 (inclusion audit of the held and sealed sources, hub-fair scorer from STEP4-SIM-LIBRARY, all-against-all both directions, recapture rule, no over-unity).\n'
t += '- Pool: %d held, sealed, secret and private-science items plus 7 tier and Version B hosts = %d scored items. The 104 dropped trapping and near-sealed pieces from the filed-apps check are 14 unique pieces repeated across apps; all 14 are in the pool and all 104 occurrences are mapped.\n' % (pool, P1['n_items'])
t += '- Counts by class: ' + ', '.join('%s %d' % (k, v) for k, v in cnt.items) + '.\n'
t += '- P1: %d two-way directions over %d items; %d pairs scored; %d same-family clone pairs masked from hub counts (TS-M media, PN-5 twins, rocket ground versions, private science); %d pairs suppressed by the non-harm boundary.\n' % (P1['n_pairs_two_way'], P1['n_items'], P1['n_pairs_scored'] // 2, P1['same_family_pairs_masked'] // 2, P1['suppressed_boundary_pairs'])
t += '- P2: the P1 pool plus the top 40 P1 pairs added back as combo items = %d items, %d two-way directions.\n' % (P2['n_items'], P2['n_pairs_two_way'])
t += '- Hub fairness: top-10 concentration P1 %s, max single-item share %s; P2 %s and %s. No item above the 0.40 flag in either pass.\n' % (P1['top10_concentration'], P1['max_share'], P2['top10_concentration'], P2['max_share'])
t += '- Non-harm boundary (design rule): small energy-only units, zero weaponization, no harmful release designs. Six sealed boundary items were scored only against safety partners (walls, sensing, control, gates); every capability pair with them was suppressed and none got a number.\n\n'
t += '## 2. Top private and held hubs (share of top-10 partner lists, P1 then P2)\n| Item | Class | P1 share | P2 share |\n|---|---|---|---|\n'
p2h = dict(P2['hubs'])
for h, v in P1['hubs']: t += '| %s | %s | %s | %s |\n' % (h, byid[h]['cls'], v, p2h.get(h, 'out of top 12'))
for h, v in P2['hubs']:
    if h not in dict(P1['hubs']): t += '| %s | %s | not in top 12 | %s |\n' % (h, byid[h]['cls'] if h in byid else 'COMBO (new in P2)', v)
t += '\nPlain reading: the defensive military hosts (records and defensive sensors, B-series, vessel defense), the probe stack, the boron target reservation, the making picks, the five sealed Syldrun options and the trapped-ion counsel check are the most connected held items. In P2 the space-beaming chain riding on the filed light path (HelioMesh plus the space side of the pure-energy path) became a new hub.\n\n'
t += '## 3. Strongest pairs (P1 top 15)\n| Pair | Score | Direction a to b | Direction b to a |\n|---|---|---|---|\n'
for p in P1['top_pairs'][:15]: t += '| %s + %s | %s | %s | %s |\n' % (p['a'], p['b'], p['score'], p['dir_ab'], p['dir_ba'])
t += '\nScores are MODELED tag-overlap pointers (hub-fair), not physics or value.\n\n'
order = [('TIER-COM', 'Commercial'), ('TIER-MIL', 'Military (defensive only)'), ('TIER-PRV', 'Private')]
t += '## 4. How the held pool tops out the tiers (Commercial, Military, Private order)\n'
for h, nm in order:
    t += '### %s\n- P1 best partners: %s\n- P2 best partners: %s\n' % (nm, ', '.join('%s (%s)' % tuple(x) for x in P1['tiers'][h]), ', '.join('%s (%s)' % tuple(x) for x in P2['tiers'][h]))
t += '### Version B hosts\n'
for h in ['VB-SPIDER', 'VB-AIO', 'VB-VESSEL', 'VB-DC']:
    t += '- %s: P1 %s; P2 %s\n' % (h, ', '.join(x[0] for x in P1['tiers'][h][:5]), ', '.join(x[0] for x in P2['tiers'][h][:5]))
t += '\n## 5. Sims (see PRIVATE-SIMS.md)\n'
for k, v in S.items:
    if not k.startswith('_'): t += '- %s: %s / %s / %s %s. %s\n' % (k, v['worst'], v['mid'], v['best'], v['unit'], v['label'])
t += '- Recapture ledger: %d routes, over-unity found: %s.\n\n' % (len(S['_recapture_ledger']), S['_rules']['over_unity_found'])
t += '## 6. Sort: counsel-filing candidates vs permanent trade secrets\n### A. Counsel-filing candidates (U.S.-only first; secrecy or export review; filing timing)\n' + lst('COUNSEL-FILING') + '\n' + lst('COUNSEL-FILING-TIMING') + '\n'
t += '### B. Counsel checks (wording and novelty, no new filing by itself)\n' + lst('COUNSEL-CHECK') + '\n'
t += '### C. Public side that may file now (making stays secret)\n' + lst('FILE-PUBLIC-SIDE') + '\n'
t += '### D. Secret now with a file-before-sale or file-before-sample trigger\n' + lst('SECRET-FBS') + '\n'
t += '### E. Permanent trade secrets (never filed)\n' + lst('PERMANENT-SECRET') + '\n'
t += '### F. Sealed boundary (pointer only, non-harm rule; nuclear-adjacent detail lives only in the nuclear-private folder)\n' + '\n'.join('- %s' % i['id'] for i in items('SEALED-BOUNDARY')) + '\n'
t += '### G. Private science (36, test directions only, no numbers added)\n- ' + ', '.join(i['id'][5:] for i in items('PRIVATE-SCIENCE')) + '\n'
t += '### H. Dropped trapping and near-sealed pieces (14 unique, 104 occurrences across filed apps; filed apps cannot be amended, so these go to later filings and counsel)\n' + lst('DROPPED-NEAR-SEALED') + '\n\n'
t += '## 7. Leftovers to watch (exact gaps kept)\n- Space-beam intensity and eye or skin safety limits: not computed; needs counsel and a safety standard.\n- Space path capture share 0.50 / 0.70 / 0.85 is ASSUMED; needs a link budget with a real receiver.\n- Radiator emissivity and temperature are ASSUMED; sun-facing load excluded.\n- F8 relay match carried as a single value (no spread in R2).\n- Syldrun security learning worst case still rising at pass 24.\n- Media TS-M01 to TS-M10, A and B have no numbers (needs_sim; recipes private).\n- Clone families score the same by tags; their real differences need their own sims.\n\n'
t += '## 8. What P2 changed\nSee P1-vs-P2-CHANGES.md. In short: one new hub from an added pair, hub list mostly the same, verdicts unchanged.\n'
wr(B + 'PRIVATE-RESULTS.md', t)
# ---------- PRIVATE-SIMS ----------
t = hdr % ('PRIVATE MAX DEC10 - SIMS', NOW) + 'Script: sims/private_sims.py. Data: sims/PRIVATE_SIMS.json. Labels: PUBLISHED (exact, unrounded), DERIVED, MODELED, ASSUMED, CARRIED (unchanged from the Dec 10 R2 run). Sims are pointers, not proof. No nuclear, blast, weapon or element-change numbers.\n\n| Sim | Unit | Worst | Middle | Best | Label | Class | Tier |\n|---|---|---|---|---|---|---|---|\n'
for k, v in S.items:
    if not k.startswith('_'): t += '| %s | %s | %s | %s | %s | %s | %s | %s |\n' % (k, v['unit'], v['worst'], v['mid'], v['best'], v['label'], v['cls'], v['tier'])
t += '\n## Verdicts\n' + ''.join('- %s: %s\n' % (k, v['verdict']) for k, v in S.items if not k.startswith('_'))
t += '\n## Recapture ledger (no over-unity)\n| Source | Route | Input share | Converter (labeled) | Returned share | Over-unity |\n|---|---|---|---|---|---|\n'
for r in S['_recapture_ledger']: t += '| %s | %s | %s | %s | %s | %s |\n' % (r['source'], r['route'], r['input_share'], r['converter_assumed'], r['returned_share'], r['over_unity'])
t += '\n## Learning curves (Syldrun security layer, MODELED)\n' + ''.join('- %s: %s\n' % (k, ', '.join(map(str, v))) for k, v in S['_learning_curves'].items)
t += '\n## Kept on purpose without numbers (needs_sim, never dropped)\n' + ''.join('- %s\n' % x for x in S['_no_number_items'])
t += '\n## Published inputs used\n- Stefan-Boltzmann constant 5.670374419e-8 W m-2 K-4 (CODATA 2018).\n- Total solar irradiance 1360.8 +/- 0.5 W/m2 (Kopp and Lean 2011, Geophysical Research Letters 38, L01706).\n- WGS 84 equatorial radius 6,378,137 m; sidereal day 86,164.0905 s; geostationary altitude 35,786 km.\n- GaAs photonic power converter 68.9 percent at 858 nm (Fraunhofer ISE, 2021), carried from R2.\n- BA conductivity about 900 / 1000 / 1300 W/m/K (Physics World, 9 Jul 2018), carried from R2; copper 401 W/m/K as used in R2.\n'
wr(B + 'PRIVATE-SIMS.md', t)
# ---------- P1 vs P2 ----------
t = hdr % ('PRIVATE MAX DEC10 - P1 vs P2 CHANGES', NOW)
t += '- P1 items %d, P2 items %d (40 top P1 pairs added back).\n- New hubs from added pairs: %s.\n- Original items that entered the top-12 hubs: %s. Left the top 12: %s.\n' % (P1['n_items'], P2['n_items'], ', '.join(X['new_hubs_from_combos']) or 'none', ', '.join(X['hubs_entered']) or 'none', ', '.join(X['hubs_left']) or 'none')
t += '- Top-10 concentration %s to %s; max share %s to %s (both under 0.40).\n' % (P1['top10_concentration'], P2['top10_concentration'], P1['max_share'], P2['max_share'])
t += '- Of the P1 top 40 original pairs, %d are still in the P2 top 40 original pairs; %d of 40 changed rank.\n' % (X['top_pairs_overlap_orig'], X['top40_rank_shift_count'])
t += '- Best partner changed for %d original items: %d now pair best with an added combo, %d moved to another original item.\n- Class verdicts changed: %d (the counsel-filing vs secret sort is set by the three-question test, not by scores).\n\n' % (X['best_partner_changed'], X['best_partner_changed_to_combo'], len(X['best_partner_changed_orig_to_orig']), X['class_verdicts_changed'])
t += 'Why ranks moved: the hub-fair scorer divides by each item\'s average pull, so adding 40 combos that reuse the space and making items lowers their lift, and the same pairs fall down the list even though their tags did not change. The one real structural change is the space-beaming chain on the filed light path forming its own hub.\n\n## Top-40 rank shifts (pair, P1 rank, P2 rank among original pairs; 0 = top)\n'
for p, a, b in X['top40_rank_shifts']: t += '- %s + %s: %s to %s\n' % (p[0], p[1], a, b)
t += '\n## Best-partner moves between original items\n' + ''.join('- %s: %s to %s\n' % tuple(x) for x in X['best_partner_changed_orig_to_orig'])
t += '\n## Tier and Version B host changes\n'
for h, (a, b) in X['tier_changes'].items: t += '- %s: P1 %s; P2 %s\n' % (h, ', '.join(x[0] for x in a), ', '.join(x[0] for x in b))
t += '\nNext pass: a P3 is only worth running if new items arrive; this P2 already shows the space-beaming chain as the only new hub.\n'
wr(B + 'P1-vs-P2-CHANGES.md', t)
# ---------- COUNSEL HANDOFF ----------
t = hdr % ('COUNSEL HANDOFF SUMMARY - PRIVATE MAX DEC10 (for patent counsel first, then Imperium)', NOW)
t += ', micro entity. This is a map, not a filing. No claim text.\n\n## 1. U.S.-only first / secrecy-review filing candidates (35 USC 181, export screen)\n'
for i in items('COUNSEL-FILING'): t += '- %s: %s\n' % (i['id'], i['text'])
t += '\nStrongest on the run: F8-055 see-through relay (civil version; MODELED relay match %s x over a plain periscope, carried), the space-beaming chain on the filed light path (HelioMesh, Sunreach, Sun ring, P24 space side; became a P2 hub), PN-8H held draft, PN-5A to PN-5D twins, and the defensive military hosts.\n\n' % S['F8-RELAY']['mid']
t += '## 2. Filing-timing items\n' + ''.join('- %s: %s\n' % (i['id'], i['text']) for i in items('COUNSEL-FILING-TIMING')) + 'Rule kept: rocket ground versions 058 to 061 are filed only on or after the space-version filing day; the engine core trick never appears in any text.\n\n'
t += '## 3. Permanent trade secrets (never filed; keep NDA and access controls)\n' + ''.join('- %s: %s\n' % (i['id'], i['text']) for i in items('PERMANENT-SECRET'))
t += '\n## 4. Secret now, with a file-before-sale or file-before-sample trigger\n' + ''.join('- %s: %s\n' % (i['id'], i['text']) for i in items('SECRET-FBS'))
t += '\n## 5. HoldGate and trapping counsel check\n- HOLDGATE-TM: HoldGate wording appears in 7 filed apps; trademark or rename question.\n- TRAPPED-ION: plain ion trapping is public science and may appear in packets (the Dec 10 rule); trapped-ion tie-ins of PN-9C and 382 and the trap-and-hold wording in PN-8E1 need counsel to confirm they read as plain trapping only.\n- Trapping wording in 5 filed apps (the  export screen moved trapped-ion and related entries to held PN-8H).\n- Element-change trapping and the alchemy nuclear side stay sealed; pointer only in the nuclear-private folder.\n- 14 unique dropped near-sealed pieces (104 occurrences) cannot be amended into filed apps (37 CFR 1.53(c)); they are for later filings or stay held.\n\n'
t += '## 6. Counsel checks on novelty\n- PPA17-NOV: PPA-17 novelty note on PN-9C heat split cells.\n- BA-056: public seed (CVT cited only) may file; making and seeding #306, #307, #309 stay secret.\n\n## 7. Sealed boundary (non-harm)\n- Six sealed items are pointer only, scored only against safety partners, with no capability numbers. project\'s rule: small energy-only units, zero weaponization.\n\n## 8. Open questions for counsel\n- Which space and military-defensive items should go U.S.-only first and in what order.\n- Whether the F8 civil version can file before a secrecy review answer.\n- HoldGate trademark path.\n- Whether trapped-ion tie-ins can stay in civil packets as plain trapping.\n'
wr(B + 'COUNSEL-HANDOFF-SUMMARY.md', t)
# ---------- nuclear pointer ----------
nb = [i for i in C['items'] if i['id'] in ('NUC-43', 'ELEM-TRAP', 'ALCHEMY')]
t = '# Nuclear pointer - PRIVATE MAX DEC10\n\nPRIVATE. Small units only, by project\'s rule. Written %s.\n\n- Nuclear-adjacent sealed items in the private max run: %s.\n- They were scored only against safety partners (walls, sensing, control, gates); all capability pairs were suppressed.\n- No nuclear, blast or element-change numbers were made or changed. Recapture rule holds (no over-unity).\n- Prior private nuclear runs in this folder remain the reference.\n- Main private results: /workspace/legal/trade-secrets-private/PRIVATE-MAX-DEC10/PRIVATE-RESULTS.md\n' % (NOW, ', '.join(i['id'] for i in nb))
wr(NB + 'NUCLEAR-POINTER-PRIVATE.md', t)
print('ok')
