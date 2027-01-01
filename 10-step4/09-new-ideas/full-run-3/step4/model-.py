#!/usr/bin/env python3
"""On-paper sim model ( / ).
Take ALL the said things and the pictures, and make them into the best combo hybrid.
The 'best combo hybrid' is the RUN'S candidate (), not the locked pick.
All options stay as modes. Lesser and matching kept ().
Public physics only as pointers. Example/assumed inputs are labelled NOT the.
Not proof, not tank/class/SOLAS, no invented checklist, no invented ship.
E_out <= E_in. HSYLCTL1 in every combine. Recapture rule. Build templates out.
Nothing into #386. Private TS named only. Max loops not started.
"""
import math, json, os, sys
from pathlib import Path
sys.path.insert(0, '/workspace/legal/09-new-ideas/full-run-/step4')
from kernels_t4030u import W, r, g, RHO_W
import ships_t4030u as sh

OUT = Path('/workspace/legal/09-new-ideas/full-run-')
REG_PATH = Path('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json')
STAMP = '2026-12-02 - on-paper model (executed first-order; not a maxloop)'
# Example hull heights for a pressure sweep ONLY — NOT the. Earlier loop used 15 m as an example.
EX_HULL_H_M = (5.0, 15.0, 40.0)  # labelled example, not the
HIS_DEPTH_TOP_M = 200.0  # the (), minimum at the TOP of the vessel

def band(frac, sea):
    Hs, Tp = sh.ss(sea)
    return r(sh.depth_frac(Tp, frac))

D5 = {k: band(0.05, sh.CASES[k]) for k in ('worst','mid','best')}
D1_SS8 = band(0.01, 'SS8 very high')

def hydrostatic_at_top:
    # P = rho g h at the 200 m (top). Public hydrostatics. Not the hull rating.
    p = RHO_W * g * HIS_DEPTH_TOP_M  # Pa
    mpa = p / 1e6
    return W(r(mpa), r(mpa), r(mpa),
             'MPa hydrostatic at the 200 m (measured at the TOP of the vessel). Public P = rho g h, rho=1025 kg/m3, g=9.81. Not a hull-strength rating. Not the material spec.',
             'PASS as public hydrostatics at the stated 200 m top; hull strength / collapse still needs_sim (no material or thickness on record)',
             note='The hull extends below 200 m by its own height; keel pressure is higher. See keel-pressure sweep (example heights, NOT the).',
             better='label')

def hydrostatic_at_keel_example:
    # Example heights ONLY, not the.
    ps = [RHO_W * g * (HIS_DEPTH_TOP_M + h) / 1e6 for h in EX_HULL_H_M]
    return W(r(ps[2]), r(ps[1]), r(ps[0]),
             'MPa hydrostatic at the keel IF an example hull height of 40 / 15 / 5 m is added below the 200 m top. EXAMPLE HEIGHTS, NOT the (15 m was an earlier labelled example). Route/ground must still fit 200 m + actual hull height. On the shelf / close to shore it surfaces.',
             'PASS as a labelled example sweep, not the spec; actual keel pressure needs the size or stays a sweep',
             note='Do not present 5/15/40 m as the.', better='label')

def paper_buoyancy_reserve:
    ws = sh.wontsink
    fc = sh.flood_compartments
    return W(
        'Afloat reserve buoyancy: the owner did not give a number. Sweep only / needs_sim as a spec. Already-run honest pointer for SUBMERGED: reserve ~0 (a hole must be matched by blowing ballast; subdivision helps, lost share ~ perm/N = %s / %s / %s).'%(fc['worst'], fc['mid'], fc['best']),
        'intact pitch/roll stability is not the same as surviving a hole ( addendum,  holes question). Hard-to-sink () is a goal, perhaps, not proven.',
        'no invented reserve or damage-stability number as the; public SAFE flood methods stay PUBLIC',
        'on-paper reserve buoyancy / damage stability (first-order pointers)',
        'PARTIAL: afloat reserve not given (needs_sim as the spec); underwater reserve ~0 is the already-run honest finding; won\'t-sink / hard-to-sink NOT proven; not a class damage-stability approval',
        better='label')

def paper_stability_gm:
    gm = sh.stability_GM
    pr = sh.pitch_roll
    gy = sh.gyro_power
    return W(
        'public GM / section pointers already run (not the beam or draft): stability_GM W/M/B %s / %s / %s; pitch-roll RAO at resonance %s / %s / %s; #390 gyro power/sizing %s / %s / %s. Gyro is included in the combo as a mode, not a lock.'%(
            gm['worst'], gm['mid'], gm['best'], pr['worst'], pr['mid'], pr['best'], gy['worst'], gy['mid'], gy['best']),
        'damping and keeping natural period off sea periods are the levers; undamped resonance is the worst case. Sketch 5 keel attempt applies as a mode; keel shape is not invented.',
        'no invented GM, period, or gyro mass as the spec; a closed seakeeping proof still needs_sim / tank',
        'on-paper intact stability / pitch-roll / gyro (public pointers + #390)',
        'PARTIAL: first-order math is consistent with a damped, not cancelled, motion; not a seakeeping approval',
        better='label')

def paper_wave_and_depth:
    return W(
        'the 200 m minimum at the TOP (), as deep as the sizes require, so it is safe from all seas. Public pointer only: SS8 5%% orbital residual ~%s m; SS6 5%% ~%s m; SS4 5%% ~%s m; SS8 1%% ~%s m. The 200 m is not replaced and is not called wrong. Rogue (surface orbital decay) and tsunami (long-wave column; safe in deep water at any depth) stay different.'%(D5['worst'], D5['mid'], D5['best'], D1_SS8),
        'on the shelf / in ports / close to shore as it allows: still surfaces (, ). Not locked as the only mode for every small surface boat. Hull height extends below 200 m; route/ground must fit.',
        '#391 wave counter / split / weaken / maybe displacement stay as modes, nothing locked',
        'on-paper wave decay vs the 200 m at the top',
        'PASS as the depth recorded plus a public pointer comparison; not a verdict that the owner is wrong; not a dive system',
        better='label')

def paper_run_resistance:
    res = sh.resistance
    return W(
        'public ITTC friction / resistance pointers already run (not the length or speed): %s / %s / %s. Stretched-walnut slenderness can cut wave-making but raises wetted length (direction only). 2-9 angular faces: more sides closer to a circle (public isoperimetric pointer); n=2 has no invented formula.'%(res['worst'], res['mid'], res['best']),
        'a hull Cd and a wave-making curve for a locked shape still needs_sim. All shapes stay modes. No invented speed, power, or length as the.',
        'E_out <= E_in on any propulsive energy path; no over-unity',
        'on-paper run / resistance (public pointers)',
        'PARTIAL: direction-of-effect math only; a closed powering prediction still needs_sim (no the size or speed)',
        better='label')

def paper_energy:
    fuel, sal, bat, th, el = sh.s393_fuel, sh.s393_salinity, sh.s393_battery, sh.s393_thermal, sh.s393_electrolysis
    return W(
        'ALL the fuel/energy/battery methods apply (#393,  "."), including flood-water reuse in the layers (, ). Already-run pointers, E_out <= E_in: fuel RT %s / %s / %s; electrolysis %s / %s / %s; sodium-ion store %s / %s / %s; salt thermal %s / %s / %s.'%(
            fuel['worst'], fuel['mid'], fuel['best'], el['worst'], el['mid'], el['best'],
            bat['worst'], bat['mid'], bat['best'], th['worst'], th['mid'], th['best']),
        'Salinity-gradient as a SEA SOURCE still fails unless waste heat already makes the brine/fresh pair (%s). Recapture <= unused return. No over-unity. Flood-water-to-energy is not free energy. HSYLCTL1 (Syldrun) is in every combine as utilization/gating only, not a source.'%(sal.get('verdict','')),
        'filter to drink is the new use; public RO/desal stay PUBLIC; energy to filter is a cost',
        'on-paper energy / reuse / #393 (E_out <= E_in)',
        'PASS as a closing of the energy math with losses; a ship-layer device still needs_sim; no invented converter',
        better='label')

def paper_shell:
    nophys = sh.shell_nophys
    outer = sh.outer_shell
    return W(
        'optional shell, with AND without both kept.  order: no-contact mags FIRST using already-the #161 #24 #381 and ion/mag/polar; IF not found then Da Vinci helix; also screws/reverse/grooves; sprockets/spokes. First-order no-contact area-share candidate %s / %s / %s (public pointer, not the). Outer-skin area share %s / %s / %s. Active centering still needs_sim (Earnshaw). Field power is a cost; E_out <= E_in.'%(
            nophys['worst'], nophys['mid'], nophys['best'], outer['worst'], outer['mid'], outer['best']),
        'sketch 7 "ship shell just one idea" is one idea, not the only shell. Placement (what and where) is a run question, not locked.',
        'attachment is not invented; nothing locked',
        'on-paper shell attachment and area ( order + drawings)',
        'PARTIAL: no-contact remains a first-order candidate; a working centering system still needs_sim',
        better='label')

def paper_drawings_and_shapes:
    inner = sh.inner_shape_fit
    sk = sh.sketches
    return W(
        'Pictures (t4010ua0 / DRAWINGS-.md): seven sketches as OPTIONS, nothing locked. Labels stay "Back view" and "ship shell just one idea". Do not call the first Bow view. Wavy lines = ocean/view, not hull (). Sketch 5 = keel attempt (shape not invented). Sketch 7 inner = the ship in whatever fits best, NOT locked as the drawn circle (). Sketch 6 zigzag is an option along bottom or sides, not required. Sketch 4 is a six-sided body with a W along the bottom, not locked as "the" tapered hexagon.',
        'Inner-shape volume-per-skin ranking (public pointer, sphere=1): sphere 1.00, egg 0.939, capsule L/D=2 0.884, hexagon prism L/D=1 0.775, tapered hexagon 0.707, others lower; ALL kept as modes. Capsule is the candidate for the gyro, not exclusive.  hexagon or tapered hexagon for inside main hull and shell options.  stretched-walnut / 2-9 sided angular face / upside-V tapers is a NEW option to try (reading of point-at-bottom and long sides is the-correctable); keep V and upside-down V (/) and all other shapes as modes. : describe from the run, logs, old stuff, and drawings — not invented.',
        'best shape is a run comparison, not pre-picked as the',
        'on-paper drawings + all shape modes (including  walnut)',
        'PASS as options from the pictures and words; nothing locked; no invented geometry beyond the words',
        better='label')

def paper_versions_types:
    return W(
        'the vessel versions: cargo vessel versions PLUS other types (,  "."). All sizes including underwater small-boat versions (kept even if they gain little). Deep-water max-cargo version: surfaces at destination, barges unload, close to shore as it allows (). Surface AND subsurface. With-shell AND without-shell.',
        'slide-open OR normal cranes, both kept; best place/s not locked; public cranes stay PUBLIC. What the ship NEEDS to pass, run, and be safe and seaworthy is in scope (/). Whatever others put in or use it for afterward is not the to invent/license. No invented regulatory checklist (). Companies or nations = customer scope, not expanded into military ().',
        'lesser and matching kept (). #37/#0858 upscale to largest possible already applies. No invented tonnage, TEU, or draft as the.',
        'on-paper versions / types / license scope',
        'PASS as a recording of the versions and scope; equipment and size numbers are not invented',
        better='label')

def paper_flood_layers:
    fc = sh.flood_compartments
    return W(
        ' (). Public volume-share still ~ perm/N = %s / %s / %s; shape does not change that simple share. Public flood compartments stay PUBLIC. For holes: quick-assemble interlocking layers using #382 (honesty: directions to test, no invented strength or cooling rate) vs other already-the interlocks; all shapes and possibilities. Layers may contain flooding stuff to flush and/or reuse for energy/fuel/batteries/anything, and filter to drink (). All those options kept.'%(fc['worst'], fc['mid'], fc['best']),
        'already-the: #146, #151, , /,  all fuels.  and  related only, not this ship\'s layers / not filter-to-drink.',
        'structural best type, layer proof, and a ship-board filter still needs_sim',
        'on-paper flood compartments + hole layers + flush/reuse/filter',
        'PARTIAL: modes + public volume-share pointer; proof of hard-to-sink and of #382 layers still needs_sim',
        better='label')

def best_combo_hybrid:
    # RUN'S candidate, not the locked pick. All options remain modes.
    return W(
        'RUN CANDIDATE (,  "best combo hybrid"), NOT the locked pick: the #394 submarine-ship hybrid, surface AND subsurface, with optional shell ( no-contact-mags FIRST as a first-order candidate, active centering needs_sim; helix/screws/sprockets kept as fallback/lesser modes; with-shell and without-shell both kept; "ship shell just one idea" stays one idea). Include #390 gyro and #391 wave counter/split/weaken as modes. Inner ship = whatever fits the job ( sketch 7), not locked as the drawn circle; capsule is the gyro candidate, not exclusive; volume ranking favors sphere/egg/short capsule; packing favors hexagon / tapered hexagon ();  stretched-walnut 2-9 / upside-V is a new try, not locked; V/upside-down V, W, keel-attempt, zigzag-option, letters, all stay modes.',
        'Deep-water versions use the 200 m minimum at the TOP, as deep as the sizes require; surface close to shore as it allows; not locked for every small surface boat. Cargo vessel versions PLUS other types (fuel carrier and the rest), all sizes including smaller ships and boats (underwater small-boat versions kept). Slide-open OR normal cranes, both kept, place not locked. Hex/hexcomb flood compartments, all types; #382 interlocking layers for holes; layer flush and/or reuse and/or filter-to-drink, all options. Hard-to-sink on its own, then with submerging and with/without shell, perhaps — goal not proven. License the vessel + what it needs to pass, run, and be safe and seaworthy, not all contents. HSYLCTL1 in every combine. E_out <= E_in. Recapture <= unused return.',
        'ALL options kept as modes. Lesser and matching kept (). Placement is test-chosen, not locked. Public standing alone stays PUBLIC. Private TS named only, not opened. This combo is on-paper first-order math, not physical proof, not a class approval, not a locked best.',
        'best combo hybrid — RUN candidate from all the words and pictures (), not the locked pick',
        'PASS as a run-candidate composition of the already-said things and drawings; nothing locked; paper math does not by itself prove seaworthy or won\'t-sink',
        better='label')

DEFS = [
    ('sim_q394_paper_hydro_top_', hydrostatic_at_top, 'public hydrostatic pressure at the 200 m top; not a strength rating',
     ['#394','#392','HSUBSHIP-DEPTH200TOP1','','','']),
    ('sim_q394_paper_hydro_keel_ex_', hydrostatic_at_keel_example, 'example keel-pressure sweep using labelled example hull heights, NOT the',
     ['#394','#392','HSUBSHIP-DEPTH200TOP1','','','']),
    ('sim_q394_paper_buoyancy_', paper_buoyancy_reserve, 'on-paper reserve / damage-stability pointers; underwater reserve ~0; not proven',
     ['#394','#392','HSUBSHIP-WONTSINK1','','','','']),
    ('sim_q394_paper_stability_', paper_stability_gm, 'on-paper GM / pitch-roll / #390 gyro pointers; not a seakeeping approval',
     ['#394','#392','#390','','']),
    ('sim_q394_paper_wave_depth_', paper_wave_and_depth, 'the 200 m at the top vs public wave-decay pointer; rogue and tsunami stay different',
     ['#394','#392','#391','','','']),
    ('sim_q394_paper_run_resist_', paper_run_resistance, 'on-paper run/resistance pointers; powering still needs_sim without the size/speed',
     ['#394','#392','#391','','','']),
    ('sim_q394_paper_energy_', paper_energy, 'on-paper energy/reuse/#393; E_out <= E_in; HSYLCTL1 utilization only; no over-unity',
     ['#394','#393','','','','','HSYLCTL1']),
    ('sim_q394_paper_shell_', paper_shell, 'on-paper shell in  order plus drawings; active centering needs_sim',
     ['#394','#392','HSHELL-ATTACH1','','','','']),
    ('sim_q394_paper_drawings_shapes_', paper_drawings_and_shapes, 'all drawings and shape modes, including walnut 2-9; nothing locked',
     ['#394','#392','','','','','','']),
    ('sim_q394_paper_versions_scope_', paper_versions_types, 'cargo vessel versions plus other types; all sizes; license the vessel + what it needs, not all contents',
     ['#394','','','','','','']),
    ('sim_q394_paper_flood_layers_', paper_flood_layers, 'hex/hexcomb all types; #382 layers; flush/reuse/filter options; proof still needs_sim',
     ['#394','#382','#146','#151','','','','']),
    ('sim_q394_best_combo_hybrid_', best_combo_hybrid, 'RUN candidate best combo hybrid from ALL the words and pictures; not the locked pick; all modes kept',
     ['#394','#390','#391','#392','#393','','','','','HSYLCTL1']),
]

def rec(sid, function, serves, w):
    ns = 'needs_sim' in (w.get('verdict') or '').lower
    return {
        'id': sid, 'function': function, 'serves': serves, 'added': STAMP,
        'needs_sim': ns, 'kind': 'sim',
        'cases': {'worst': w.get('worst'), 'middle': w.get('mid'), 'best': w.get('best')},
        'executed': True, 'executed_in': '- on-paper model (2026-12-02 PT)',
        'loop_status': 'executed (on-paper first-order model, public physics; not a maxloop)',
        'loop_verdict': w.get('verdict',''), 'unit': w.get('unit',''),
        'note': w.get('note',''), 'better': w.get('better','label'),
    }

def main:
    results, records, ran, still = {}, [], [], []
    for sid, fn, function, serves in DEFS:
        w = fn
        rec_ = rec(sid, function, serves, w)
        results[sid] = {**w, 'executed': True, 'id': sid, 'serves': serves}
        records.append(rec_); ran.append(sid)
        if rec_['needs_sim']:
            still.append(sid)
    # also fold in the already-executed - live-add results
    prevp = OUT / 'LIVE-ADD---SIMS.json'
    prev = json.loads(prevp.read_text) if prevp.exists else {}
    payload = {
        'stamp': STAMP,
        'question_': '?',
        'answer': 'Yes: this on-paper sim model from the words and pictures. The ship is not invented.',
        'instruction_': '',
        'best_combo_hybrid': 'RUN candidate, not the locked pick — see sim_q394_best_combo_hybrid_',
        'maxloops_started': False,
        'from_start_rerun': False,
        'example_hull_heights_m_NOT_HIS': list(EX_HULL_H_M),
        'his_depth_top_m': HIS_DEPTH_TOP_M,
        'public_pointers': {
            'SS8_SS6_SS4_5pct_m': [D5['worst'], D5['mid'], D5['best']],
            'SS8_1pct_m': D1_SS8,
            'hydrostatic_MPa_at_200m_top': r(RHO_W*g*HIS_DEPTH_TOP_M/1e6),
            'hydrostatic_MPa_keel_example_5_15_40m': [r(RHO_W*g*(HIS_DEPTH_TOP_M+h)/1e6) for h in EX_HULL_H_M],
        },
        'drawings': '/workspace/legal/09-new-ideas/eaw-mods-/drawings-/',
        'drawings_notes': '/workspace/legal/09-new-ideas/eaw-mods-/drawings-/DRAWINGS-.md',
        'n_model_executed': len(ran),
        'model_ids': ran,
        'model_executed_but_proof_still_needs_sim': still,
        'prior_live_add_executed': prev.get('executed_ids', []),
        'prior_live_add_n': prev.get('n_executed', 0),
        'sims': results,
        'note': 'On-paper first-order only. Not proof, not class/SOLAS/tank. No invented checklist or ship. E_out <= E_in. Max loops have not started.',
    }
    outp = OUT / 'MODEL--.json'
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
    print('MODEL_EXECUTED', len(ran))
    print('PROOF_STILL_NEEDS_SIM', len(still))
    for s in still: print('  still', s)
    print('REGISTRY_ADDED', added, 'n', len(REG['sims']), 'executed_true', et)
    print('WROTE', outp)
    for sid in ran:
        print(' ', sid, '::', results[sid]['verdict'][:180])

if __name__ == '__main__':
    main
