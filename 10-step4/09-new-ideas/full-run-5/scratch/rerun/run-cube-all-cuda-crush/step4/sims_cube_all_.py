""" part 1: cube light-trap rooms + diodes applied to every device-family item (and the rest of the master where it fits).
Model-only, needs bench. Reuses  cube sims and  W11 results; W1 numbers from CUDA-WEAK-SPOTS (on record)."""
import json, collections, itertools
K = json.load(open('/workspace/legal/09-new-ideas/full-run-/scratch/rerun/run-cuda-w11-/step4/SIM-CUBE-.json'))
CASES = ('worst', 'mid', 'best')
cap = K['light_sweep_top'][0]['capture']; leak = K['light_sweep_top'][0]['leak']
import math
leak_dB = [10 * math.log10(x) for x in leak]
energy = [K['light_energy_best'][c]['link_energy_saved_frac'] * 100 for c in CASES]
# hex rooms vs cube rooms vs the filed hypercube (512 nodes): hypercube mean distance = d/2 * N/(N-1)
hyper = 9 / 2 * 512 / 511
hexm, cubm = K['hops']['hex-prism lattice (8 doors)']['mean'], K['hops']['cube lattice (6 doors)']['mean']
hop_cut = 1 - hexm / cubm
f_half = (1.329, 1.255, 1.191)   # W1 on record: decode x if per-step message delay halves (worst/mid/best)
share = [2 * (1 - 1 / f) for f in f_half]
w1_gain = [1 / (1 - hop_cut * s) for s in share]
# blocking diodes (public typical forward drops): Schottky 0.30-0.45 V, Si 0.6-0.7 V, ideal-diode MOSFET controller 20-50 mV
def drop_pct(v_drop, rail): return 100 * v_drop / rail
diode = {
 'Schottky on 0.65 V core rail': [drop_pct(x, 0.65) for x in (0.45, 0.35, 0.30)],
 'ideal-diode (MOSFET) on 0.65 V core rail': [drop_pct(x, 0.65) for x in (0.05, 0.03, 0.02)],
 'ideal-diode on 12 V feed': [drop_pct(x, 12) for x in (0.05, 0.03, 0.02)],
 'ideal-diode on 48 V feed': [drop_pct(x, 48) for x in (0.05, 0.03, 0.02)],
}
cool_reach_cut = 1 - 0.373 / 1.001          # registered : hex 15% hollow vs solid square
am_idle = (0.25, 3.6, 14.25)                 # registered  (same mechanism, not new credit)
kv_rooms = 3.5                               # : tailored rooms at k=16 (= continuous compaction, not additive)
R = lambda v, fmt='{:.2f}': ' / '.join(fmt.format(x) for x in v)
LIGHT = f"stray light caught {R([c*100 for c in cap],'{:.0f}')}%; neighbour leak {R(leak_dB,'{:.0f}')} dB (vs about -3 dB with clear walls); energy back {R(energy,'{:.2f}')}% of link energy"
ROUTE = f"hex rooms: {hop_cut*100:.1f}% fewer hops than cube rooms (512 cells); where chip-to-chip delay binds, decode +{R([(g-1)*100 for g in w1_gain],'{:.1f}')}%"
HYPER = f"the filed hypercube links average {hyper:.2f} hops vs hex rooms {hexm:.2f}: hypercube already better, so hex rooms are neutral there"
COOL = f"hex/hex-capsule with 15% hollow core: {cool_reach_cut*100:.0f}% shorter cooling reach than a solid square (registered )"
PHYS = "physical Rubik turns take 10-100 ms (assumed): too slow for per-token or per-layer work; OK only for second-scale module or route changes"
SEAL = "moving parts inside a sealed, bonded unit add wear, particles and seal risk (no figure)"
DIODE_CORE = f"blocking diode on the 0.65 V core rail: Schottky loses {R(diode['Schottky on 0.65 V core rail'],'{:.0f}')}% (HURTS); ideal-diode {R(diode['ideal-diode (MOSFET) on 0.65 V core rail'],'{:.1f}')}%"
DIODE_FEED = f"ideal-diode blocking at the feed: 48 V {R(diode['ideal-diode on 48 V feed'],'{:.2f}')}%, 12 V {R(diode['ideal-diode on 12 V feed'],'{:.2f}')}% loss; blocks back-feed and fault current"
PIN = "PIN catch diodes at stray-light points absorb and register the stray (same capture as the room funnel); an electrical blocking diode does not stop light"
ITEMS = [
 # item, knobs that apply -> (verdict, note)
 ('Crystal unit (, sealed hex-capsule stack)', [('rooms+mirror+funnel at prism edges', 'helps', LIGHT), ('PIN catch diodes', 'helps', PIN), ('shape', 'neutral', 'already hex-capsule with hollow core; no double credit'), ('physical Rubik moves', 'hurts', SEAL), ('switched doors', 'neutral', 'already electrically switched'), ('blocking diodes', 'mixed', DIODE_CORE + '; ' + DIODE_FEED)]),
 ('GPU tiers C/M/P (max GPU block)', [('rooms (KV / cache, virtual)', 'neutral', f'+{kv_rooms}% KV memory at k=16, same as continuous compaction (not additive)'), ('hex door mesh on die (NoC)', 'helps', f'{hop_cut*100:.1f}% fewer hops; speed effect needs_sim'), ('physical Rubik moves', 'hurts', SEAL), ('blocking diodes', 'mixed', DIODE_CORE)]),
 ('HBM / memory towers', [('KV rooms + compaction (W11)', 'helps', 'see Part 2 (level with best public on paper)'), ('tunnel layer', 'neutral', 'already counted ()'), ('shape', 'neutral', 'cooling already from the tunnel layer'), ('physical moves', 'hurts', SEAL)]),
 ('Prism optical memory / HBM stack (#7)', [('rooms+mirror+funnel', 'helps', LIGHT), ('PIN catch diodes', 'helps', PIN), ('capsule rooms', 'helps', 'capsule is best light-trap shape (mid capture 74% vs cube 66%)')]),
 ('CPU core (#36 / #214)', [('hex door mesh (NoC)', 'helps', f'{hop_cut*100:.1f}% fewer hops; speed needs_sim'), ('shape (if edge-cooled module)', 'helps', COOL), ('blocking diodes', 'mixed', DIODE_CORE), ('physical moves', 'hurts', SEAL)]),
 ('Cores + spare cores (PICK265)', [('switched doors to spares', 'neutral', 'electrical rerouting already does it (1 spare in 19 -> 97-99.97% yield)'), ('physical Rubik swap of spares', 'hurts', PHYS + '; ' + SEAL)]),
 ('Converters: bit/prism converter pair (#92/#96/#216)', [('rooms+mirror+funnel', 'helps', LIGHT), ('PIN monitor diodes', 'helps', 'colour lock without heaters (already counted in prism 8-11%); extra: stray registered'), ('blocking diodes on DC side', 'helps', DIODE_FEED)]),
 ('Reverse prism / prism pair (#19 / #190 / )', [('rooms+mirror+funnel', 'helps', LIGHT), ('PIN catch diodes', 'helps', PIN), ('corner-only retro mirrors', 'hurts', 'send light back out the entry (2% caught)')]),
 ('Rack pads / wrap ()', [('physical Rubik moves (module rotate / swap)', 'helps', PHYS + '; serviceability and hot-spot rotation at hour scale (no figure)'), ('shape (pads)', 'neutral', 'pads are thin; reach already short'), ('ideal-diode blocking at pad power', 'helps', DIODE_FEED)]),
 ('Superunit (#265)', [('hex rooms mesh', 'helps', ROUTE), ('physical moves (tray-level)', 'helps', PHYS), ('rooms+mirror at optical joints', 'helps', LIGHT)]),
 ('RACKLINK (#266) / chip-to-chip', [('hex rooms mesh', 'neutral', HYPER + '; ' + ROUTE + ' applies only against a cube-room mesh'), ('rooms+mirror+funnel at optical joints', 'helps', LIGHT), ('PIN catch diodes', 'helps', PIN), ('faster link for KV divert', 'helps', 'ceiling +11 / +6 / +1% decode over NVLink-C2C, see Part 2')]),
 ('H-tree superlink (#286)', [('hex rooms', 'neutral', 'equal-length tree, not a mesh; lattice doors do not apply'), ('catch rooms at optical branch splits', 'helps', LIGHT), ('ideal-diode at branch feeds', 'helps', DIODE_FEED)]),
 ('K4 super path / W2 light path (PN-8A)', [('rooms+mirror+funnel at joints', 'helps', LIGHT), ('PIN catch diodes', 'helps', PIN), ('as KV divert link', 'helps', 'link ceiling +11 / +6 / +1% over C2C; no measured K4 bandwidth')]),
 ('Syldrun (software)', [('rooms as isolation compartments with switched doors', 'helps', 'containment/security (ties to #87 rooms, S-gaps); needs_sim, no figure'), ('learning which room / when to compact', 'helps', 'compaction-interval learner 64.5% -> 97.5% correct in 6 passes ()'), ('learned recall for KV divert', 'helps', 'the biggest new lever in Part 2 (assumption the bench must confirm)')]),
 ('CUDA KV (W11)', [('tailored rooms', 'neutral', f'+{kv_rooms}% (same as k=16)'), ('switched doors = compaction', 'helps', 'doors (token moves) do the freeing; slides alone free nothing'), ('physical moves', 'hurts', PHYS)]),
 ('HoldGates (#9 / #188) in rooms', [('catch gates per room', 'helps', 'hold-then-release at clog points; light version = PIN catch (no new figure)')]),
 ('Altermagnet layer ()', [('AM hold of room / door states', 'neutral', f'idle power {R(am_idle,"{:.2f}")}% saved (registered; same mechanism, not added again)'), ('as KV divert tier on-package', 'helps', 'bounded by the link ceiling (+11 / +6 / +1%)')]),
 ('Gel / water cube ()', [('as clear core of a light room', 'hurts', 'water absorbs strongly at 1.3-1.55 um (public spectra): bad for IR rooms; OK for visible/blue only'), ('as burst buffer', 'neutral', 'unchanged (5-46 s)')]),
 ('Cooling plates / ducts / surfaces ( / )', [('room shapes', 'neutral', 'slot tunnels and louvered/wavy + dimples/pimples already the winners'), ('mirror shells', 'neutral', 'no thermal role')]),
 ('Power delivery (4-side feed, base converters, )', [('blocking diodes', 'mixed', DIODE_FEED + '; ' + DIODE_CORE), ('rooms', 'neutral', 'no light')]),
 ('Energy door / store / feed doors (#147 / #149)', [('room doors (more, bigger)', 'helps', f'{hop_cut*100:.1f}% fewer hops with 8-door rooms'), ('ideal-diode blocking', 'helps', DIODE_FEED)]),
 ('Fiber / new cables / lens refocus (#193 / #201 / #202 / #206)', [('mirror rooms at joints and refocus points', 'helps', LIGHT), ('PIN catch diodes', 'helps', PIN)]),
 ('Nested conversion core (#238)', [('capsule room around inner core', 'helps', 'capsule best for light trapping (needs_sim on conversion gain)')]),
 ('HELIOMESH beams (#323 family)', [('catch rooms at receivers', 'helps', LIGHT + ' (receiver side only; free-space capture needs_sim)')]),
 ('Batteries / stores (#269)', [('ideal-diode blocking', 'helps', DIODE_FEED + ' (public practice)'), ('rooms', 'neutral', 'no light')]),
]
def loop_per_item:
    """keep adding every variant marked helps (and mixed with the safe form) until a full pass adds nothing"""
    out = {}
    for name, kn in ITEMS:
        chosen = set; rounds = 0
        while True:
            rounds += 1; added = False
            for k, v, n in kn:
                if v in ('helps', 'mixed') and k not in chosen: chosen.add(k); added = True
            if not added: break
        out[name] = dict(top_tier=sorted(chosen), lower_or_option=[k for k, v, n in kn if k not in chosen], rounds=rounds)
    return out
def main:
    tally = collections.Counter(v for _, kn in ITEMS for _, v, _ in kn)
    out = dict(items=[dict(item=n, knobs=[dict(knob=k, verdict=v, numbers=nt) for k, v, nt in kn]) for n, kn in ITEMS],
               tally=dict(tally), loop=loop_per_item, constants=dict(capture=cap, leak_dB=leak_dB, energy_pct=energy, hop_cut=hop_cut, hypercube_mean=hyper,
               hex_mean=hexm, cube_mean=cubm, w1_gain=w1_gain, diode=diode, cool_reach_cut=cool_reach_cut),
               tests=dict(hypercube_beats_hex=hyper < hexm, w1_gain_small=all(g < 1.1 for g in w1_gain), schottky_core_hurts=min(diode['Schottky on 0.65 V core rail']) > 30,
                          ideal_48V_tiny=max(diode['ideal-diode on 48 V feed']) < 0.2, every_item_has_verdict=all(len(kn) > 0 for _, kn in ITEMS)))
    json.dump(out, open('SIM-CUBE-ALL-.json', 'w'), indent=1)
    return out
if __name__ == '__main__':
    o = main; print(o['tests'], o['tally'], len(ITEMS)); print(LIGHT); print(ROUTE); print(HYPER); print(DIODE_CORE); print(DIODE_FEED)
