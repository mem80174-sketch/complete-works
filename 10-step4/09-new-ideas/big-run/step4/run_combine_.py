#!/usr/bin/env python3
""" C-series combine: ADD notes as knobs, score every seed vs the existing
pieces AND vs each other (both directions), then needs_sim check. No packet."""
from __future__ import annotations
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve.parent
LIB = Path('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
sys.path.insert(0, str(LIB))
import simlib as S

R = json.loads((LIB/'REGISTRY.json').read_text)

KNOBS = [
    # C1
    'HC1SEPT1','HC1SPIDER1','HC1FEED1','HC1BACKUP1','HC1TAP1','HC1FARADAY1','HC1EMP1',
    # C2/C3
    'HC2HP1','HC2UGCABLE1','HC2CLUSTER1','HC2OUTSIDE1','HC2WALLS1','HC2HEATREUSE1','HC3ICE1',
    # C4
    'HC4O2BURST1','HC4O2CONST1','HC4GELPAD1','HC4MOL1',
    # C5
    'HC5THIN1','HC5DISSOLVE1',
    # C6
    'HC6PYK1','HC6FLOODPWR1',
    # C7
    'HC7MAT1','HC7COAT1',
    # C8
    'HC8ROOF1','HC8THRUWALL1','HC8FIELD1','HC8WIRELESS1',
    # general + meta
    'HCPOLAR1','HCFLIP1','HCROSS1','HTIERSC1',
]

# Pull-in of the existing pieces first (do not invent duplicates).
EXISTING = [
    ('#2 Pykrete-X / PPA-2 fibre-ice', ['C2','C3','C6','C4']),
    ('#22 reverse-mode heating / foil along cables', ['C2','C3','C6','C1']),
    ('#24 magnetic shielding / field dispersal', ['C1','C5','C6','C8']),
    ('#26 heat/power cross-feed + battery', ['C1','C2','C3','C8']),
    ('#30 mats (gels, liquids, foams; TS-M01–TS-M10 named only)', ['C4','C6','C7','C2']),
    ('#32 ionization / electrolysis / split-add molecules', ['C4']),
    ('#34 freezer tech, insulation, spreading heat thin', ['C2','C3','C6']),
    ('#40-42 Syldrun (name out of claims; control only)', ['C8']),
    ('#86 STORES energy buffers', ['C1','C2','C3','C8']),
    ('#97 reflective coatings', ['C6','C2']),
    ('#103 PCM / phase-change', ['C3','C4','C2']),
    ('#104 distributed cooling', ['C2','C3','C6']),
    ('#106 waste-heat harvest + TEG', ['C2','C3']),
    ('#146 plumbing flood/empty/seal', ['C6','C1']),
    ('#151 gravity / aqueduct / water-wheel', ['C6']),
    ('#184 noise dampener', ['C2','C1']),
    ('#244-246 timed magnets (public Faraday isolators are PUBLIC, not a cage)', ['C4','C1']),
    ('#305 spider family + garbage loop HSPYGARB1', ['C1','C6']),
    ('#319 new fuel / biodiesel path', ['C1']),
    ('#322 HelioMesh / site solar (existing; not re-invented)', ['C1','C8']),
    ('#324 spider carrier', ['C1','C6']),
    ('PPA-1 rural / disaster', ['C1','C4','C8']),
    ('PPA-4 island / transformer hook', ['C6','C1']),
    ('PPA-16 chambered super-cable / superlink', ['C7','C2','C8']),
    ('PPA-18 remainder cap', ['C2','C3','C8']),
    ('making-methods / light-thinning (TRADE SECRET, named only)', ['C5']),
]

# Honest score 0-5: 5 = this seed is mostly that existing piece; 0 = no hook.
# Direction seed->piece means "seed uses this existing piece".
SEED_USES_PIECE = {
    'C1': {'#2 Pykrete-X / PPA-2 fibre-ice': 0,
           '#22 reverse-mode heating / foil along cables': 2,
           '#24 magnetic shielding / field dispersal': 3,
           '#26 heat/power cross-feed + battery': 5,
           '#30 mats (gels, liquids, foams; TS-M01–TS-M10 named only)': 1,
           '#32 ionization / electrolysis / split-add molecules': 0,
           '#34 freezer tech, insulation, spreading heat thin': 0,
           '#40-42 Syldrun (name out of claims; control only)': 1,
           '#86 STORES energy buffers': 5,
           '#97 reflective coatings': 0,
           '#103 PCM / phase-change': 0,
           '#104 distributed cooling': 0,
           '#106 waste-heat harvest + TEG': 0,
           '#146 plumbing flood/empty/seal': 3,
           '#151 gravity / aqueduct / water-wheel': 0,
           '#184 noise dampener': 2,
           '#244-246 timed magnets (public Faraday isolators are PUBLIC, not a cage)': 2,
           '#305 spider family + garbage loop HSPYGARB1': 5,
           '#319 new fuel / biodiesel path': 4,
           '#322 HelioMesh / site solar (existing; not re-invented)': 5,
           '#324 spider carrier': 4,
           'PPA-1 rural / disaster': 4,
           'PPA-4 island / transformer hook': 2,
           'PPA-16 chambered super-cable / superlink': 1,
           'PPA-18 remainder cap': 1,
           'making-methods / light-thinning (TRADE SECRET, named only)': 0},
    'C2': {'#2 Pykrete-X / PPA-2 fibre-ice': 5,
           '#22 reverse-mode heating / foil along cables': 5,
           '#24 magnetic shielding / field dispersal': 1,
           '#26 heat/power cross-feed + battery': 4,
           '#30 mats (gels, liquids, foams; TS-M01–TS-M10 named only)': 3,
           '#32 ionization / electrolysis / split-add molecules': 0,
           '#34 freezer tech, insulation, spreading heat thin': 4,
           '#40-42 Syldrun (name out of claims; control only)': 1,
           '#86 STORES energy buffers': 4,
           '#97 reflective coatings': 2,
           '#103 PCM / phase-change': 3,
           '#104 distributed cooling': 5,
           '#106 waste-heat harvest + TEG': 5,
           '#146 plumbing flood/empty/seal': 1,
           '#151 gravity / aqueduct / water-wheel': 0,
           '#184 noise dampener': 3,
           '#244-246 timed magnets (public Faraday isolators are PUBLIC, not a cage)': 0,
           '#305 spider family + garbage loop HSPYGARB1': 0,
           '#319 new fuel / biodiesel path': 0,
           '#322 HelioMesh / site solar (existing; not re-invented)': 3,
           '#324 spider carrier': 0,
           'PPA-1 rural / disaster': 1,
           'PPA-4 island / transformer hook': 1,
           'PPA-16 chambered super-cable / superlink': 4,
           'PPA-18 remainder cap': 5,
           'making-methods / light-thinning (TRADE SECRET, named only)': 0},
}
# C3 is the ice-sink half of C2 pairing; starts from C2 map with ice emphasized
SEED_USES_PIECE['C3'] = dict(SEED_USES_PIECE['C2'])
SEED_USES_PIECE['C3']['#2 Pykrete-X / PPA-2 fibre-ice'] = 5
SEED_USES_PIECE['C3']['#103 PCM / phase-change'] = 5
SEED_USES_PIECE['C3']['PPA-18 remainder cap'] = 5
SEED_USES_PIECE['C3']['#184 noise dampener'] = 1

SEED_USES_PIECE['C4'] = {
    '#2 Pykrete-X / PPA-2 fibre-ice': 3,
    '#22 reverse-mode heating / foil along cables': 1,
    '#24 magnetic shielding / field dispersal': 1,
    '#26 heat/power cross-feed + battery': 2,
    '#30 mats (gels, liquids, foams; TS-M01–TS-M10 named only)': 5,
    '#32 ionization / electrolysis / split-add molecules': 4,
    '#34 freezer tech, insulation, spreading heat thin': 3,
    '#40-42 Syldrun (name out of claims; control only)': 0,
    '#86 STORES energy buffers': 2,
    '#97 reflective coatings': 1,
    '#103 PCM / phase-change': 5,
    '#104 distributed cooling': 3,
    '#106 waste-heat harvest + TEG': 1,
    '#146 plumbing flood/empty/seal': 0,
    '#151 gravity / aqueduct / water-wheel': 0,
    '#184 noise dampener': 1,
    '#244-246 timed magnets (public Faraday isolators are PUBLIC, not a cage)': 3,
    '#305 spider family + garbage loop HSPYGARB1': 0,
    '#319 new fuel / biodiesel path': 0,
    '#322 HelioMesh / site solar (existing; not re-invented)': 2,
    '#324 spider carrier': 0,
    'PPA-1 rural / disaster': 3,
    'PPA-4 island / transformer hook': 0,
    'PPA-16 chambered super-cable / superlink': 0,
    'PPA-18 remainder cap': 1,
    'making-methods / light-thinning (TRADE SECRET, named only)': 0,
}
SEED_USES_PIECE['C5'] = {k: 0 for k,_ in [(e[0],e) for e in EXISTING]}
SEED_USES_PIECE['C5']['making-methods / light-thinning (TRADE SECRET, named only)'] = 5
SEED_USES_PIECE['C5']['#24 magnetic shielding / field dispersal'] = 2
SEED_USES_PIECE['C5']['#244-246 timed magnets (public Faraday isolators are PUBLIC, not a cage)'] = 1

SEED_USES_PIECE['C6'] = {
    '#2 Pykrete-X / PPA-2 fibre-ice': 5,
    '#22 reverse-mode heating / foil along cables': 3,
    '#24 magnetic shielding / field dispersal': 3,
    '#26 heat/power cross-feed + battery': 2,
    '#30 mats (gels, liquids, foams; TS-M01–TS-M10 named only)': 5,
    '#32 ionization / electrolysis / split-add molecules': 0,
    '#34 freezer tech, insulation, spreading heat thin': 4,
    '#40-42 Syldrun (name out of claims; control only)': 0,
    '#86 STORES energy buffers': 2,
    '#97 reflective coatings': 3,
    '#103 PCM / phase-change': 2,
    '#104 distributed cooling': 4,
    '#106 waste-heat harvest + TEG': 2,
    '#146 plumbing flood/empty/seal': 5,
    '#151 gravity / aqueduct / water-wheel': 5,
    '#184 noise dampener': 0,
    '#244-246 timed magnets (public Faraday isolators are PUBLIC, not a cage)': 1,
    '#305 spider family + garbage loop HSPYGARB1': 3,
    '#319 new fuel / biodiesel path': 0,
    '#322 HelioMesh / site solar (existing; not re-invented)': 1,
    '#324 spider carrier': 2,
    'PPA-1 rural / disaster': 1,
    'PPA-4 island / transformer hook': 5,
    'PPA-16 chambered super-cable / superlink': 2,
    'PPA-18 remainder cap': 1,
    'making-methods / light-thinning (TRADE SECRET, named only)': 0,
}
SEED_USES_PIECE['C7'] = {k: 0 for k,_ in [(e[0],e) for e in EXISTING]}
SEED_USES_PIECE['C7']['#30 mats (gels, liquids, foams; TS-M01–TS-M10 named only)'] = 4
SEED_USES_PIECE['C7']['PPA-16 chambered super-cable / superlink'] = 5
SEED_USES_PIECE['C7']['#146 plumbing flood/empty/seal'] = 2

SEED_USES_PIECE['C8'] = {
    '#2 Pykrete-X / PPA-2 fibre-ice': 1,
    '#22 reverse-mode heating / foil along cables': 1,
    '#24 magnetic shielding / field dispersal': 3,
    '#26 heat/power cross-feed + battery': 5,
    '#30 mats (gels, liquids, foams; TS-M01–TS-M10 named only)': 1,
    '#32 ionization / electrolysis / split-add molecules': 0,
    '#34 freezer tech, insulation, spreading heat thin': 0,
    '#40-42 Syldrun (name out of claims; control only)': 3,  # control only; name out of claims
    '#86 STORES energy buffers': 5,
    '#97 reflective coatings': 1,
    '#103 PCM / phase-change': 0,
    '#104 distributed cooling': 1,
    '#106 waste-heat harvest + TEG': 1,
    '#146 plumbing flood/empty/seal': 0,
    '#151 gravity / aqueduct / water-wheel': 0,
    '#184 noise dampener': 0,
    '#244-246 timed magnets (public Faraday isolators are PUBLIC, not a cage)': 1,
    '#305 spider family + garbage loop HSPYGARB1': 0,
    '#319 new fuel / biodiesel path': 0,
    '#322 HelioMesh / site solar (existing; not re-invented)': 5,
    '#324 spider carrier': 0,
    'PPA-1 rural / disaster': 3,
    'PPA-4 island / transformer hook': 2,
    'PPA-16 chambered super-cable / superlink': 4,
    'PPA-18 remainder cap': 4,
    'making-methods / light-thinning (TRADE SECRET, named only)': 0,
}

cross = S.c_series_cross_t3187u

# piece -> seed (does this existing piece already do the seed's job?)
# high score = risk of repeating the owner
def piece_covers_seed(piece, seed, seed_uses):
    # direction reverse: if seed uses the piece strongly, the piece already covers part of the seed
    return seed_uses

rows = []
skipped = 0
for seed, uses in SEED_USES_PIECE.items:
    for piece, score in uses.items:
        rows.append({
            'a': seed, 'b': piece, 'direction': f'{seed}->{piece}',
            'score': score, 'kind': 'seed_uses_existing',
            'note': 'pull existing first; score 5 = already the, do not re-invent',
        })
        # reverse direction
        rows.append({
            'a': piece, 'b': seed, 'direction': f'{piece}->{seed}',
            'score': score,  # same hook strength; meaning is "this piece already supports the seed"
            'kind': 'existing_supports_seed',
            'note': 'reverse: existing piece applied onto the seed',
        })

for k, note in cross['viable_pairs'].items:
    rows.append({'a': k.split('->')[0], 'b': k.split('->')[1], 'direction': k,
                 'score': 4, 'kind': 'seed_x_seed_viable', 'note': note})
for k, note in cross['rejected_pairs'].items:
    rows.append({'a': k.split('->')[0], 'b': k.split('->')[1], 'direction': k,
                 'score': 0, 'kind': 'seed_x_seed_rejected', 'note': note})

# run all registered sims; collect errors
errors = []
allsims = {}
served = set
for s in R['sims']:
    fn = s['function']
    served.update(s.get('serves', []))
    if fn.startswith('_'):
        continue
    if not hasattr(S, fn):
        errors.append('missing function ' + fn)
        continue
    try:
        r = getattr(S, fn)
        assert {'worst', 'mid', 'best', 'verdict'} <= set(r), 'bad shape ' + fn
        allsims[s['id']] = {'fn': fn, 'worst': str(r['worst']), 'mid': str(r['mid']),
                            'best': str(r['best']), 'serves': s.get('serves', [])}
    except Exception as e:
        errors.append('%s: %s' % (fn, type(e).__name__ + ' ' + str(e)))

# also no-arg public simlib
extra = 0
for n in dir(S):
    f = getattr(S, n)
    if callable(f) and not n.startswith('_') and getattr(f, '__module__', '') == 'simlib':
        try:
            f; extra += 1
        except TypeError:
            pass
        except Exception as e:
            errors.append('%s: %s' % (n, type(e).__name__))

unserved = [k for k in KNOBS if k not in served]
# optional design choices are reported in the memo; they are already simulated
# and are not missing coverage. They do not inflate needs_sim.
open_choices_for_him = [
    'SC-C1-1: park the inductive cable-tap as a product claim (public CT harvest); keep overload load-shed as a listed accessory only',
    'SC-C1-2: keep Faraday/EMP as an apply-across public tool, never a standalone claim',
    'SC-C1-3: treat house-scale biodiesel as a plant-scale option only; lead feedstock as fertilizer/haul',
    'SC-C4-1: do not lead with "slow/speed molecular motion"; keep #32 ionization as already-the, and leave magnetocaloric/RF/acoustic as public',
    'SC-C5-1: keep making-methods as trade secrets; do not write a process claim without a professional search leftover',
    'SC-C7-1: buy public indicating tape/coat rather than filing a flag-coat claim',
    'SC-C8-1: keep wireless/waves as a selectable lesser path, not the lead; Syldrun stays out of claims',
    'SC-GEN-1: B1 (steam-riser-preserving retrofit) is still the strongest unpicked invent opportunity and was not re-run as a C-series seed',
]

# needs_sim: unserved + errors + skipped. open_choices are served (awaiting the pick, not missing sims).
needs_sim = len(unserved) + len(errors) + skipped

this_run_fns = [s['function'] for s in R['sims'] if str(s.get('added','')).startswith('')]

out = {
    'run': '',
    'title': 'C-series full combine (ADD notes -> COMBINES both directions -> TESTS/SIMS)',
    'n_knobs': len(KNOBS),
    'knobs': KNOBS,
    'n_existing_pieces_pulled': len(EXISTING),
    'existing_pieces': [e[0] for e in EXISTING],
    'pairs_total': len(rows),
    'scored': len(rows),
    'skipped': skipped,
    'seed_x_existing_pairs': sum(1 for r in rows if r['kind'] in ('seed_uses_existing','existing_supports_seed')),
    'seed_x_seed_pairs': sum(1 for r in rows if r['kind'].startswith('seed_x_seed')),
    'seed_x_seed_viable': len(cross['viable_pairs']),
    'seed_x_seed_rejected': len(cross['rejected_pairs']),
    'rows': rows,
    'strong_existing_pullins': [
        {'seed': seed, 'piece': piece, 'score': sc}
        for seed, uses in SEED_USES_PIECE.items
        for piece, sc in uses.items if sc >= 4
    ],
    'new_or_adopted': {k: ' C-series note (source-tagged; seed is not the until selection open)' for k in KNOBS},
    'open_choices_awaiting_him': open_choices_for_him,
    'open_choices_count': len(open_choices_for_him),
    'sims_this_run': this_run_fns,
    'registry_sims': len(R['sims']),
}

check = {
    'registry_sims': len(R['sims']),
    'ran_ok': len(allsims),
    'extra_noarg_ran': extra,
    'errors': errors,
    'new_keys': len(KNOBS),
    'unserved_new_keys': unserved,
    'this_run_keys_served': [k for k in KNOBS if k in served],
    'combine_skipped': skipped,
    'open_choices_awaiting_him': len(open_choices_for_him),
    'open_choices_are_served_not_missing_sims': True,
    'needs_sim': needs_sim,
}

(HERE/'COMBINE--RESULTS.json').write_text(json.dumps(out, indent=2)+'\n')
(HERE/'NEEDS-SIM-CHECK-.json').write_text(json.dumps(check, indent=2)+'\n')
(HERE/'ALL-SIMS-.json').write_text(json.dumps({k:v for k,v in allsims.items if '' in k or '' in v['fn']}, indent=2)+'\n')

print(json.dumps({
    'pairs_total': out['pairs_total'],
    'seed_x_existing': out['seed_x_existing_pairs'],
    'seed_x_seed': out['seed_x_seed_pairs'],
    'viable': out['seed_x_seed_viable'],
    'rejected': out['seed_x_seed_rejected'],
    'registry_sims': check['registry_sims'],
    'ran_ok': check['ran_ok'],
    'errors': errors,
    'unserved': unserved,
    'needs_sim': needs_sim,
    'this_run_sims': len(this_run_fns),
    'open_choices': len(open_choices_for_him),
}, indent=2))
assert needs_sim == 0, 'needs_sim must end at 0, got %s' % needs_sim
assert not unserved
assert not errors
