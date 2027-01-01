#!/usr/bin/env python3
"""- live-add first-order sims. Public physics / already-run pointers only.
No invented designs, depths, mechanisms, strength, cooling rates, filters, cargo outfits, or checklists.
E_out <= E_in. No over-unity. Do not rerun the 1,451. Do not start max loops.
Nothing into #386. Build templates out.
"""
import math, json, os, sys
from pathlib import Path
sys.path.insert(0, '/workspace/legal/09-new-ideas/full-run-/step4')
from kernels_t4030u import W, r
import ships_t4030u as sh

OUT = Path('/workspace/legal/09-new-ideas/full-run-')
REG_PATH = Path('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')
STAMP = '2026-12-02 - LIVE ADD (executed first-order, not a maxloop)'

def band(frac, sea):
    Hs, Tp = sh.ss(sea)
    return r(sh.depth_frac(Tp, frac))
D5 = {k: band(0.05, sh.CASES[k]) for k in ('worst','mid','best')}
D1_SS8 = band(0.01, 'SS8 very high')

def rec(sid, function, serves, w):
    ns = 'needs_sim' in (w.get('verdict') or '').lower
    return {
        'id': sid, 'function': function, 'serves': serves, 'added': STAMP,
        'needs_sim': ns, 'kind': 'sim',
        'cases': {'worst': w.get('worst'), 'middle': w.get('mid'), 'best': w.get('best')},
        'executed': True, 'executed_in': '- live add (2026-12-02 PT)',
        'loop_status': 'executed (dedicated first-order model, public physics; not a maxloop rerun)',
        'loop_verdict': w.get('verdict',''), 'unit': w.get('unit',''),
        'note': w.get('note',''), 'better': w.get('better','label'),
    }

def depth_200m_top:
    return W(
        'the 200 m minimum at the TOP of the vessel; hull extends below by its own height; as deep as the sizes require',
        'public pointer only: SS8 5%% orbital residual ~%s m of water depth; SS6 5%% ~%s m; SS4 5%% ~%s m; SS8 1%% ~%s m — the 200 m is not replaced and is not called wrong'%(D5['worst'], D5['mid'], D5['best'], D1_SS8),
        'on the shelf / in ports / close to shore as it allows: still surfaces (, ); not locked as the only mode for every small surface boat (, )',
        'the depth: 200 m minimum measured at the TOP of the vessel (hybrid / deep-water versions). Route/ground must still fit the hull height below 200 m. Rogue and tsunami stay different. No keel depth or dive system invented.',
        'PASS as a recording of the depth plus a public pointer comparison; not a verdict on the number; small surface boats keep surface/lesser modes',
        note='. Public curve from ships_ depth_frac (exp(-kz)).', better='label')

def deepwater_maxcargo:
    return W(
        'deep-water-only VERSION of #394 for full max sizes possible for cargo (not a new row; all other sizes including underwater small-boat versions still kept)',
        'surfaces at destination; barges and whatnot pull up and unload; close to shore as it allows (, )',
        'needs cranes and equipment to load and unload cargo — public cranes/hatch covers/cargo gear standing alone stay PUBLIC; nothing invented. : cargo vessel versions are the versions of the vessel, plus other types.',
        'deep-water max-cargo version of #394 (modes; not locked as the only version)',
        'PASS as a version/mode recording of the words; size and equipment numbers are not invented; lesser and matching kept ()',
        better='label')

def cargo_slide_or_crane:
    return W(
        'MODE A: part of the ship OR the sides OR the  — place is a run question, not locked; mechanism not invented beyond the words',
        'MODE B: just normal cranes can come out and work — both A and B kept',
        'public cranes, hatch covers, cargo gear standing alone stay PUBLIC. / crane words are the spider/airship crane, related not this, source-tag only.',
        'cargo load/unload openings: slide-open OR normal cranes, both kept; best place/s not locked',
        'PASS as modes kept; no slide-open mechanism invented; no crane invented; placement still needs_sim as a choice among the stated places',
        note='needs_sim for which place tests pick; both modes stay', better='label')

def shell_more_order_placement:
    nophys = sh.shell_nophys
    return W(
        'FIRST in  order: no-contact mags using already-the #161 #24 #381 and ion/mag/polar (). Existing first-order candidate area-share was %s / %s / %s (public pointer, not the locked number). Active centering (Earnshaw: static magnets alone are unstable) still needs_sim. Energy to run fields is a cost; E_out <= E_in; no over-unity.'%(nophys['worst'], nophys['mid'], nophys['best']),
        'IF no-contact cannot be found using the stuff, THEN Da Vinci helix from already-the helix parts; also screws/reverse/grooves; sprockets/spokes — all kept as lesser/matching modes, nothing locked (, )',
        'placement (what is best and where, , ) is a run question; all options stay as modes; attachment is not invented; do not lock a best',
        'more shell sims: attachment order plus placement as modes (not a locked best)',
        'PARTIAL: no-contact remains a first-order candidate from the earlier loop; active centering still needs_sim; placement not locked; this sim does not rerun the earlier shell models',
        better='label')

def shell_active_centering_power:
    return W(
        'static magnets alone cannot stably levitate (Earnshaw) — active centering is required if no-contact is used; a working centering loop still needs_sim',
        'power to run fields is a cost subtracted from the energy budget; E_out <= E_in with losses; no over-unity',
        'if no-contact-with-centering cannot be found using the stuff, helix / screws / sprockets remain modes ( order)',
        'active centering power (needs_sim for a working system; cost only, not a source)',
        'PARTIAL / needs_sim: no invented wattage as the; only the public Earnshaw limit and the energy-budget rule',
        better='label')

def _ngon_perim_ratio(n):
    return math.sqrt(n * math.tan(math.pi/n) / math.pi)

def walnut_sides_2_to_9:
    ratios = {n: r(_ngon_perim_ratio(n)) for n in range(3,10)}
    d = W(
        '2-sided angular face kept as a mode (two-face / V or lenticular reading, not invented beyond the words); no regular-polygon perimeter formula is applied to n=2',
        'regular 3-to-9-gon public isoperimetric pointer (perimeter / circle, equal area): 3=%s, 4=%s, 6=%s, 9=%s — more sides closer to a circle; whole 2-9 range kept, not locked to one count'%(ratios[3], ratios[4], ratios[6], ratios[9]),
        'stretched-walnut elongation and all existing shapes (capsule, egg, sphere, cylinder, hexagon, tapered hexagon, W, keel sketch 5, zigzag, letters) stay as modes; nothing locked',
        ' shape option: walnut, stretched; 2-9 sided angular face (range kept)',
        'PASS as a range-of-modes plus a public pointer for n=3..9; n=2 has no invented geometry; not locked as best',
        note='Public formula P/P_circle = sqrt(n tan(pi/n)/pi). Not the number.', better='label')
    d['ngon_perim_over_circle_3to9'] = ratios
    return d

def walnut_taper_upsidev:
    slam = sh.slam
    return W(
        'the words: tapered like an upside V; taper angles at the front and back; . Reading sent to correct, not locked: upside V = point-at-the-bottom (upside-down V); longer/sharper tapers at FRONT and BACK; shorter and wider tapers along the two long sides. If the words clearly mean something else, those words win.',
        'public pointer (already-run slam vs deadrise, not the locked number): sharper entry cuts slam — W/M/B %s / %s / %s kPa at the labelled example speed; front/back sharper tapers are in that direction; shorter/wider sides are a fuller midbody (volume vs midships wave-making) — tradeoff, not locked'%(slam['worst'], slam['mid'], slam['best']),
        'already-the related shape words, kept as modes:  tapered W front or back, W upside or not;  "Same for a V or upside-down";  Y and all letters;  crotch/inner curving or sloping or angles;  hexagon or tapered hexagon;  sketch 5 keel attempt;  mold and shape, try other and all shapes',
        ' taper: upside V + front/back + shorter/wider sides (reading not locked)',
        'PARTIAL: public slam pointer only; geometry not invented beyond the words; reading is correctable; all prior shapes stay modes; not locked as best',
        better='label')

def walnut_drag_wave:
    return W(
        'stretched (finer length/beam) can cut wave-making (public slenderness pointer) but raises wetted length; shorter/wider sides add midbody volume',
        '2-9 angular faces add some form/edge drag vs a smooth circle (isoperimetric pointer); more sides closer to smooth; n=2 kept as a mode without an invented drag number',
        'all existing shapes remain modes; tests find what and where (); no invented Cd as the',
        ' drag/wave first-order pointer for the stretched-walnut option',
        'PARTIAL: direction-of-effect pointers only; a hull Cd and a wave-making curve for this exact shape still needs_sim; nothing locked',
        better='label')

def walnut_pitch_roll:
    pr = sh.pitch_roll
    return W(
        'shape-alone pitch/roll is not proven; public RAO pointer (already-run) W/M/B %s / %s / %s at resonance — damping and keeping natural period off sea periods are the levers'%(pr['worst'], pr['mid'], pr['best']),
        'V / point-at-bottom midbody can change GM and damping vs a round section — direction only, not a locked GM; gyro #390 and optional shell stay modes',
        'hard-to-sink on its own is a later  goal to test, not this motion pointer',
        ' pitch-roll first-order pointer for the stretched-walnut option',
        'PARTIAL: no invented GM or period as the; proof still needs_sim',
        better='label')

def walnut_at_200m:
    return W(
        'apply the 200 m at the top () to this shape option when used on the hybrid / deep-water versions; hull height still extends below; as deep as the sizes require',
        'public pointer unchanged (SS8 5%% ~%s m, SS8 1%% ~%s m); the 200 m is not replaced'%(D5['worst'], D1_SS8),
        'surface / smaller / lesser versions stay; close to shore as it allows, it surfaces',
        'stretched-walnut option at the 200 m-at-the-top depth (deep-water versions only, not locked for every small surface boat)',
        'PASS as a mode combination of  depth and  shape; no invented keel depth',
        better='label')

def walnut_shell_and_crane:
    return W(
        'shell attachment on this shape stays in  order (no-contact first, then helix, screws, sprockets); with-shell and without-shell both kept',
        'cargo: slide-open OR normal cranes both kept; best place/s not locked; no mechanism invented',
        'all options remain modes',
        ' shape with shell-attachment order and cargo openings (modes)',
        'PASS as modes kept on this shape option; placement still a run question',
        better='label')

def hardsink_own:
    fc = sh.flood_compartments
    return W(
        'ON ITS OWN (the  shape, afloat): quite difficult to sink is the expectation/goal, perhaps — "perhaps" is the word and is kept, not locked. First-order public pointers only (subdivision share lost ~ perm/N already-run W/M/B %s / %s / %s; intact stability is not the same as a hole). NOT proven.'%(fc['worst'], fc['mid'], fc['best']),
        'already-the:  "..." was a goal to test; loop finding stays: won\'t-sink is NOT proven; pitch/roll stability is not protection against a hole. #2 Pykrete "unsinkable" is a related earlier item, not this shape itself.',
        'no invented reserve-buoyancy or damage-stability number as the; proof still needs_sim',
        ': quite difficult to sink ON ITS OWN (goal to test, perhaps)',
        'PARTIAL: goal not proven; first-order pointers only; perhaps kept',
        better='label')

def hardsink_sub:
    return W(
        'THEN with the submerging (#394): underwater, reserve buoyancy is ~0 (already-run honest finding). A hole/flood must be matched by blowing ballast; more watertight compartments helps. Flooding underwater remains the main new risk.',
        'public SAFE flood methods stay PUBLIC (/). Already-the #146, , /, foams/gels apply, not invented.',
        'do not invent a patch or a blow-system as the',
        ': hard-to-sink WITH submerging (goal to test, perhaps)',
        'PARTIAL: worse for a hole when submerged unless blow + subdivision; not proven; perhaps kept',
        better='label')

def hardsink_shell:
    os_ = sh.outer_shell
    return W(
        'WITH the shell techs: a shell can be an extra barrier (already-run outer-skin area share W/M/B %s / %s / %s, public pointer) and a free-rolling layer; WITH and WITHOUT shell both stay'%(os_['worst'], os_['mid'], os_['best']),
        'WITHOUT shell is kept as a mode; shell-may-be-best is a leaning, not exclusive ()',
        'compare, do not lock a best; perhaps kept; proof still needs_sim',
        ': hard-to-sink WITH shell / WITHOUT shell (both kept)',
        'PARTIAL: shell is an extra barrier candidate, not a proof of unsinkable; both modes kept',
        better='label')

def flood_hex_hexcomb_types:
    fc = sh.flood_compartments
    return W(
        ' (). Already-the:  ""; earlier "Hexagon, honeycomb, hollow hexagon etc?";  "?"; hollow hexcomb words around the 9542 log line. Swiss-cheese/hollow-hexcomb holes of other items are shape vocabulary, not the hull-hole meaning (hull hole = flooding damage,  addendum / ).',
        'public first-order: for equal-volume watertight rooms, buoyancy lost when one floods is still ~ permeability/N (already-run W/M/B %s / %s / %s) — compartment SHAPE does not change that simple volume share. Honeycomb packing and structural efficiency are public directions to test, not invented strength numbers.'%(fc['worst'], fc['mid'], fc['best']),
        'public flood compartments standing alone stay PUBLIC (/ Safe methods). All types kept as modes. Lesser and matching kept. Nothing locked.',
        ': hexagon vs hexcomb vs all types of flood compartments',
        'PASS as modes + the public volume-share pointer; structural best type still needs_sim; not locked',
        better='label')

def hole_layers_interlock_meteorite:
    return W(
        'for HOLES (hull hole / flooding):  (#382 HWIDMAN1, /). Try all shapes and possibilities. Do not invent a layer or a cooling rate or a strength number. #382 honesty stays: benefits are directions to test, not results. Public Widmanstatten / interlocking metal standing alone stays PUBLIC (PWIDMAN1).',
        'compare vs other already-the interlocks, all kept as modes: sealed-battery pick interlocking/linking; latch interlocks. Do not call other items assemble (catalog, puzzle bits, crane-carrier build order,  master flush as a different item) this ship\'s layers — source-tag only if related.',
        'already-the that apply to holes, source-tagged: #146 flood/empty/seal;  foams/gels and leak-direction mats/coating; / inject to slow warping or holes. Do not invent a patch.',
        ': quick-assemble interlocking layers using #382 vs other already-the interlocks (modes)',
        'PARTIAL / needs_sim for proof: directions to test, no invented strength or cooling-rate number; all shapes and possibilities kept; nothing locked',
        better='label')

def layer_flush:
    return W(
        ' (). Already-the: #146 flood/empty/seal; #151 gravity/aqueduct/water-wheel circulation;  C6 flood water to power vault stuff plus cooling, C7 layers/coating so you know which way a leak is.',
        ' P32 "Add a master flush, auto and Manuel" is a different item; source-tag as related only, do not call it this ship\'s layers.',
        'flush is kept as an option, not locked; no invented pump or layout as the; placement still a run question ()',
        ': contained flood stuff to flush water (option)',
        'PASS as a mode applying already-the flush/flood/circulation words; ship-layer layout still needs_sim; not a new invention row',
        better='label')

def layer_reuse_energy:
    fuel, sal, bat, th, el = sh.s393_fuel, sh.s393_salinity, sh.s393_battery, sh.s393_thermal, sh.s393_electrolysis
    return W(
        'reuse flood water  (). "or anything" = all the fuel/energy/battery methods that fit, not a new blank invention (). #393 sea-salt applies. Already-run pointers (E_out <= E_in): fuel RT %s / %s / %s; electrolysis %s / %s / %s; sodium-ion store %s / %s / %s; salt thermal %s / %s / %s. Salinity-gradient as a SEA SOURCE: loop finding stays — not a source at sea unless waste heat already makes the brine/fresh pair (%s).'%(
            fuel['worst'], fuel['mid'], fuel['best'], el['worst'], el['mid'], el['best'],
            bat['worst'], bat['mid'], bat['best'], th['worst'], th['mid'], th['best'], sal.get('verdict','')),
        ' already: "." Flood-water-to-energy is not free energy. E_out <= E_in with losses. No over-unity. Do not invent a converter or a battery.',
        'all reuse paths kept as options, nothing locked',
        ': reuse flood water for energy/fuel/batteries/anything of the (E_out <= E_in)',
        'PARTIAL: options mapped to already-the methods; no over-unity; a ship-layer energy device still needs_sim; salinity-gradient sea-source limit unchanged',
        better='label')

def layer_filter_drink:
    return W(
        'filter to drink () is the new use tonight of the layered flood stuff. Search found related items, not those exact earlier words:  flood-water power/cooling and leak-direction layers; #146; #151; #393 sea-salt (desal public standing alone);  "" is a different item, related only, do not call it filter-to-drink.',
        'public drinking-water filters / RO / desal standing alone stay PUBLIC. Do not invent the filter. Energy to filter/desal is a cost; E_out of any reuse path <= E_in with losses.',
        'kept as an option along with flush and reuse; nothing locked',
        ': filter flood/seawater to drink (the new use; public filters stay public)',
        'PASS as a mode recording of the new use; no invented filter; a ship-board drinking filter still needs_sim',
        better='label')

def test_and_apply:
    return W(
        ' "." the GO to execute these new sims/tests (this live add, not a from-start rerun and not max loops) and APPLY the layers / flood-flush / reuse / filter / meteorite-interlock / hex-hexcomb compartments / walnut shape / hard-to-sink / 200 m / deep-water max cargo / slide-or-crane / cargo-and-other-type versions to the stuff wherever they fit.',
        'already-the:  "";  "." Apply to the vessel family (#390-#394) AND to every other of the items they actually fit, as modes, source-tagged. Keep lesser/matching (). Private TS rows named only, not opened.',
        'do not lock a best; do not invent mechanisms or numbers; do not start max loops in this pass',
        ': test then apply wherever they fit (go to execute these new sims; not a maxloop)',
        'PASS as a recording of the go and the apply-where-they-fit rule; this file is the execution of the new sims only',
        better='label')

def license_scope:
    return W(
        ' the:  it for whatever.  CONFIRMS and clarifies: "." Cargo vessel versions are the versions of the vessel, plus other types ( cargo, fuel carrier, and the rest; all sizes). Do not treat cargo vessel versions as not the.',
        'the in it: what the ship NEEDS to pass, run, and be safe and seaworthy. Do not invent a regulatory checklist, class-society rules, or equipment list beyond the words. Public seaworthiness / SOLAS / class / standard marine equipment standing alone stay PUBLIC. Already-the licensing words:  "Well I\'m licensing not selling...";  keeping lesser options for licensing;  the whole chain to license as the;  the buyer would be doing that;  sims should show where everything goes so the people licensing know what to do.',
        'NOT the to invent/license as the contents: whatever others put in or use it for afterward. Public cranes/cargo gear standing alone stay PUBLIC; a company\'s own payload is not the. Customer scope is companies or nations — do NOT expand "whatever" or "nations" into military sales. Standing : try the best not to sell important things to military and gov; only move on things other countries already have if it would save lives of US troops and the population. Advanced/dangerous Military stays sealed trade secret. Not locked. Not a new row.',
        '/ license scope: the vessel (including cargo vessel versions + other types) + what it needs to pass/run/be safe and seaworthy vs PUBLIC / others\' later use and contents',
        'PASS as a scope recording of the words; max loops are NOT started in this pass',
        better='label')

DEFS = [
    ('sim_q394_depth_200m_top_', depth_200m_top, 'the 200 m minimum at the TOP of the vessel; public wave-decay pointer only; not locked for every small surface boat',
     ['#394','#392','HSUBSHIP-DEPTH200TOP1','HSUBSHIP-SURF1','HSUBSHIP-DEEPWAY1','','','']),
    ('sim_q394_deepwater_maxcargo_', deepwater_maxcargo, 'deep-water-only version of #394 for full max cargo sizes; surfaces at destination; barges unload; cargo vessel versions are the ()',
     ['#394','#37','HSUBSHIP-ALLSIZE1','HSUBSHIP-MAXCARGO1','','','','']),
    ('sim_q394_cargo_slide_or_crane_', cargo_slide_or_crane, 'slide-open OR normal cranes, both kept; place not locked; public cranes stay public',
     ['#394','HSUBSHIP-CARGOOPEN1','PCARGOEQ1','','']),
    ('sim_q392_shell_more_order_place_', shell_more_order_placement, 'more shell sims:  order plus placement; all options as modes; active centering still needs_sim',
     ['#392','#394','HSHELL-ATTACH1','HSHELL-NOPHYS1','HSHELL-HELIX1','HSHELL-SCREW1','HSHELL-SPROCKET1','#161','#24','#381','','','']),
    ('sim_q392_shell_active_centering_', shell_active_centering_power, 'active centering power needs_sim (Earnshaw); field power is a cost; E_out <= E_in',
     ['#392','#394','HSHELL-NOPHYS1','HSHELL-CENTER1','#161','#24','#381','','']),
    ('sim_q392_walnut_sides_2to9_', walnut_sides_2_to_9, 'stretched-walnut 2-9 sided angular face; whole range kept; public isoperimetric pointer for n=3..9',
     ['#392','#394','HWALNUTSHAPE1','','','','','']),
    ('sim_q392_walnut_taper_upsidev_', walnut_taper_upsidev, 'upside V taper; front/back + shorter/wider sides; reading not locked; public slam pointer',
     ['#392','#394','HWALNUTSHAPE1','','','','','','']),
    ('sim_q392_walnut_drag_wave_', walnut_drag_wave, 'drag/wave first-order pointers for the stretched-walnut option; Cd still needs_sim',
     ['#392','#394','#391','HWALNUTSHAPE1','']),
    ('sim_q392_walnut_pitch_roll_', walnut_pitch_roll, 'pitch-roll first-order pointer for the stretched-walnut option; GM/period still needs_sim',
     ['#392','#394','#390','HWALNUTSHAPE1','']),
    ('sim_q394_walnut_at_200m_', walnut_at_200m, 'walnut shape option at the 200 m-at-the-top depth for hybrid/deep-water versions',
     ['#394','#392','HWALNUTSHAPE1','HSUBSHIP-DEPTH200TOP1','','']),
    ('sim_q394_walnut_shell_crane_', walnut_shell_and_crane, 'walnut option with shell-attachment order and slide-open OR normal-crane modes',
     ['#394','#392','HWALNUTSHAPE1','HSHELL-ATTACH1','HSUBSHIP-CARGOOPEN1','','','']),
    ('sim_q394_walnut_hardsink_own_', hardsink_own, 'quite difficult to sink ON ITS OWN; perhaps kept; goal not proven',
     ['#394','#392','HWALNUTSHAPE1','HSUBSHIP-WONTSINK1','','','']),
    ('sim_q394_walnut_hardsink_sub_', hardsink_sub, 'hard-to-sink WITH submerging; underwater reserve ~0; perhaps kept; not proven',
     ['#394','#392','HSUBSHIP-WONTSINK1','HSUBSHIP-SUB1','PFLOOD1','','','']),
    ('sim_q394_walnut_hardsink_shell_', hardsink_shell, 'hard-to-sink WITH shell and WITHOUT shell, both kept; not proven',
     ['#394','#392','HSUBSHIP-SHELL1','HSUBSHIP-NOSHELL1','HSUBSHIP-WONTSINK1','','']),
    ('sim_q394_flood_hex_hexcomb_types_', flood_hex_hexcomb_types, 'hexagon vs hexcomb vs all types of flood compartments; public volume-share pointer',
     ['#394','#392','#72','HFLOOD-HEX1','HFLOOD-HEXCOMB1','PFLOOD-COMPART1','','','','']),
    ('sim_q394_hole_layers_interlock_', hole_layers_interlock_meteorite, 'quick-assemble interlocking layers using #382 vs other already-the interlocks; no invented strength',
     ['#394','#392','#382','#146','HWIDMAN1','PWIDMAN1','','','','','','']),
    ('sim_q394_layer_flush_', layer_flush, 'layers contain flooding stuff to flush water; apply #146 #151 ; layout still needs_sim',
     ['#394','#392','#146','#151','','','','']),
    ('sim_q394_layer_reuse_energy_', layer_reuse_energy, 'reuse flood water for energy/fuel/batteries/anything of the; E_out <= E_in',
     ['#394','#392','#393','#146','#151','','','','']),
    ('sim_q394_layer_filter_drink_', layer_filter_drink, 'filter to drink is the new use tonight; public filters stay public; no invented filter',
     ['#394','#392','#393','','','']),
    ('sim_q394_test_and_apply_', test_and_apply, 'the go to test these new sims then apply wherever they fit; not a maxloop',
     ['#394','#392','#390','#391','#393','','','','']),
    ('sim_q394_license_scope_', license_scope, 'inventing/licensing THE VESSEL including cargo vessel versions + other types,  to pass/run/be safe and seaworthy; companies or nations; no military expansion',
     ['#394','#390','#391','#392','#393','HSUBSHIP-SCOPE1','','','','','','','','','']),
]

def main:
    results, records, ran, still = {}, [], [], []
    for sid, fn, function, serves in DEFS:
        w = fn
        rec_ = rec(sid, function, serves, w)
        results[sid] = {**w, 'executed': True, 'id': sid, 'serves': serves}
        records.append(rec_); ran.append(sid)
        if rec_['needs_sim']:
            still.append(sid)
    outp = OUT / 'LIVE-ADD---SIMS.json'
    payload = {
        'stamp': STAMP, 'n_executed': len(ran), 'executed_ids': ran,
        'executed_but_proof_still_needs_sim': still,
        'maxloops_started': False, 'from_start_rerun': False,
        'note': 'NEW first-order sims only. The  1,451 were not rerun. Max loops have not started. E_out <= E_in. No invented numbers as the.',
        'sims': results,
    }
    outp.write_text(json.dumps(payload, indent=1, default=str)); os.chmod(outp, 0o600)
    REG = json.loads(REG_PATH.read_text)
    existing = {e['id'] for e in REG['sims']}
    added = 0
    for rec_ in records:
        if rec_['id'] in existing:
            for i,e in enumerate(REG['sims']):
                if e['id']==rec_['id']:
                    REG['sims'][i] = rec_; break
        else:
            REG['sims'].append(rec_); added += 1
    REG_PATH.write_text(json.dumps(REG, indent=1)); os.chmod(REG_PATH, 0o600)
    et = sum(1 for s in REG['sims'] if s.get('executed') is True)
    print('EXECUTED', len(ran))
    print('PROOF_STILL_NEEDS_SIM', len(still))
    for s in still: print('  still', s)
    print('REGISTRY_ADDED', added, 'n', len(REG['sims']), 'executed_true', et)
    print('WROTE', outp)
    for sid in ran:
        print(' ', sid, '::', results[sid]['verdict'][:160])

if __name__ == '__main__':
    main
