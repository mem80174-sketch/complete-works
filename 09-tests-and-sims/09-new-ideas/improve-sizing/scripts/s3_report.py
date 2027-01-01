"""Build IMPROVE-SIZING-.md / rows CSV / sealed OPTIONAL-IMPLEMENTATIONS / PRIVATE-HELD from outputs/fixes.json."""
import json, csv, os, collections
D = 'repo-path/legal/09-new-ideas/improve-sizing-/'
R = json.load(open(D + 'outputs/fixes.json')); P = json.load(open(D + 'outputs/private_held.json'))
rows = {int(x['row']): x for x in csv.DictReader(open('repo-path/legal/09-new-ideas/maxed-audit-/MAXED-AUDIT-ROWS-.csv')) if x['tech_tag'] == 'ROOM TO IMPROVE'}
assert len(rows) == 42
HELD = {318, 322}
NP, ST, NW = 'NEW PROVISIONAL SOON', 'STACK AT CONVERSION', 'NOT WORTH IT'
# headline per group: (current, best fix, new figure, gain abs, gain %, confidence, recommendation, short plain name)
H = {
 'G1': ('0.027 of diesel range per kg (sodium-ion, mid)', "E-fuel from the plant in the same drive (P); hybrid 0.51 (M); Li-S 0.084 (C)", '1.0 of diesel (SOFC-GT up to 1.6)', '+0.973', '+3,604%', 'medium (public energy figures; sim)', ST),
 'G2': ('7.6 deg field, 78% light (mid)', 'The lens stack + 3 prisms side by side as a compound array (P); lens stack alone 28 deg (M)', '84 deg field, 77% light', '+76.6 deg', '+1,008% field; -1.6 pts light', 'low (first-order optics; tube size ASSUMED; seams not modelled)', ST),
 'G3': ('1.193x the cost of LFP + diesel (mid)', 'Syldrun flex 30% + more heat recapture (P); flex only 1.122 (M); heat only 1.140 (C)', '1.083x', '-0.110', '-9.2%', 'low (flex share and heat capture ASSUMED)', NW),
 'G4': ('42.2% laser energy saved (worst); 76.9% mid', 'Longer latch-held bursts, 1,024 bits (P); 256 bits (M)', '49.5% worst; 79.8% mid', '+7.3 pts worst; +2.9 mid', '+17% worst; +3.8% mid', 'medium (formula; rates ASSUMED)', NW),
 'G5': ('8.8 years to clear (mid)', '3x the rafts from the self-building factory (M)', '2.9 years', '-5.9 yr', '-67% (but 3x cost)', 'low (catch rate unknown)', NW),
 'G6': ('space watering costs ~2,657x more energy per tonne than desalting', 'Drop space watering; the Earth-side wave/island plant (already wins)', 'n/a', 'n/a', 'n/a', 'high (orbital energy)', NW),
 'G7': ('0.15 brightness match vs bright sky (worst); 1.7% of view directions (mid)', 'Reflective under-layer (the #97) + prisms sending 9 views (the #112/#113)', '0.44 match in shade (1.0 sunlit); 15.3% of view directions', '+0.29 match; +13.6 pts views', '+193% match; +800% views', 'medium (public daylight values; reflectance ASSUMED)', ST),
 'G8': ('83 layers needed to match DRAM', '4 colours x 2 brightness levels per spot (P); 4 colours 21 (M); 2 colours 42 (C)', '11 layers', '-72 layers', '-87%', 'low (crosstalk not modelled)', ST),
 'G9': ('PASS (no shortfall; frame strength needs a test)', 'none - re-tag WAITING ON REAL TESTING', 'n/a', 'n/a', 'n/a', 'n/a', NW),
 'G10': ('flag is the storm-air FAIL, not this item', 'none - re-tag WAITING ON REAL TESTING', 'n/a', 'n/a', 'n/a', 'n/a', NW),
 'G11': ('wide core carries ~20 MHz km; narrowing loses light', 'none beats the brightness rule; at most "never narrows"', 'n/a', 'n/a', 'n/a', 'high (physics)', NW),
 'G12': ('0.14 dB/km best glass', 'Air-core guiding by angle-bounce (the #201 words) = public hollow-core fibre', '0.091 dB/km (published record)', '-0.049 dB/km', '-35% loss (+54% span)', 'high for the number (published), but public prior art', NW),
 'G13': ('fails as worded; ~7.0 effective bits at 10 GHz', "Reword to 'minimal analog' (the #222) + the optics converter as sampler (#216)", '~10.3 effective bits', '+3.3 bits', '+47%', 'medium (standard formula)', ST),
 'G14': ('11.11% of the link on marks (worst); 3.03% mid', 'One capsule round a bigger group of bits + marks sized by distance (the #224) (P)', '0.39% worst; 0.16% mid', '-10.7 pts worst', '-96%', 'medium (arithmetic; group size ASSUMED)', ST),
 'G15': ('30% of a 1 V signal lost per diode (mid; 10-70%)', "Diodes as a lining along the sides (the 'lined with diodes'), not across the path", '2.0% at 10 GHz (0% at 1 GHz; 14.7% at 30 GHz)', '-28 pts', '-93%', 'medium (datasheet part)', ST),
 'G16': ('1,000-100,000x slower than logic', 'none - the on/off use already passes; re-tag AT LIMIT', 'n/a', 'n/a', 'n/a', 'high (mechanics)', NW),
 'G17': ('12.4% of exhaust heat back as electricity (mid)', 'Cascade: cell cold side at 80 C, leftover heat used as heat (the #106/#26) (M); better material ZT 1.5: 15.9% (C)', '19.9% work-equivalent (73% of the heat put to some use)', '+7.5 pts', '+61%', 'low-medium (heat-use share ASSUMED)', NP),
 'G18': ('322 km battery plane (mid)', 'Hydrogen + fuel cell from the fuel sweep (P); Li-S 610 km (M); solid-state 441 km (C)', '1,588 km', '+1,266 km', '+393%', 'medium (library model)', ST),
 'G19': ('whole clear airframe fails on toughness (0.12x aluminium)', 'none from the words closes it; see-through panels already pass', 'n/a', 'n/a', 'n/a', 'high (materials physics)', NW),
 'G20': ('0 of 5 object classes at worst', 'none clearly from the words (option sealed)', 'n/a', 'n/a', 'n/a', 'n/a', NW),
 'G21': ('$1.54/L e-diesel vs ~$0.75/L fossil (mid)', 'none: even free power leaves $0.95/L (1.27x fossil)', 'n/a', 'n/a', 'n/a', 'medium', NW),
 'G22': ('13.8% of near-field tsunamis met in time (worst)', "Fast inflate-style rise (the #262 'apply it to the rest') + automatic rise because it is undoable (the #302)", '99.5%', '+85.7 pts', '+621%', 'low-medium (5-min rise ASSUMED reachable)', ST),
 'G23': ('72.9% of the wave energy passes one row (crest 80% of depth)', "Several rows ( 'Multplie pillar or rows'): 3 rows 38.8% (M); 5 rows at 90% crest 4.3% (P)", '4.3% passes', '-68.6 pts', '-94%', 'low (linear wave model; no resonance)', ST),
 'G24': ('$1.54 per litre of work (mid), ~2.1x fossil', 'Use it in the SOFC-GT form (#319)', '$0.96 per diesel-equivalent litre (~1.28x fossil)', '-$0.59', '-38%', 'low (stack cost not included)', ST),
 'G25': ('78.4 t payload (mid)', 'none new: the short-hop mode (112.8 t) already logged and filed', 'n/a', 'n/a', 'n/a', 'high (rotor physics)', NW),
 'G26': ('17.0x power cut still needed (DIMM slot)', "Size the towers to the stick's own link speed (the 'smaller stacks and or less', )", '0.21x (fits; E3.S 0.03x, card 0.02x) before the interface chip', '-16.8x', '-99%', 'low (interface chip power not modelled)', NP),
}
g_of = {n: k for k, v in R.items for n in v['rows']}
PN = {r: x for r, x in rows.items}
def short(n):
    nm = PN[n]['name']; return (nm[:78] + '…') if len(nm) > 80 else nm
out = []
for n in sorted(rows):
    x = rows[n]
    if n in HELD:
        out.append(dict(row=n, name=short(n), filing=x['filing_status'], deadline='held', group='sealed', current='sealed', best_fix='sealed', new_figure='sealed', gain_abs='sealed', gain_pct='sealed', confidence='sealed', physics_bound='sealed', new_matter='sealed', mismatch='', recommendation='sealed (held for counsel review)'))
        continue
    g = g_of[n]; v = R[g]; h = H[g]
    rec = h[6]
    dl = x['twelve_month_date'] or 'none (unfiled)'
    out.append(dict(row=n, name=short(n), filing=x['filing_status'], deadline=dl, group=g, current=h[0], best_fix=h[1], new_figure=h[2], gain_abs=h[3], gain_pct=h[4], confidence=h[5] + '; sim only, needs real-world test', physics_bound=v['physics_bound'], new_matter=v['new_matter'], mismatch=v.get('mismatch', ''), recommendation=rec + ((' - by ' + dl) if rec == ST else '')))
with open(D + 'IMPROVE-SIZING-ROWS-.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys)); w.writeheader; w.writerows(out)
cnt = collections.Counter(o['recommendation'].split(' - ')[0] for o in out)
# ---------- markdown ----------
L = []
L.append('# Improvement sizing for the 42 "room to improve" items ()')
L.append('Private to the project (sole inventor). Built Tue Dec 1, 2026 (PT). Not a filing. Nothing filed, sent or changed in any packet.')
L.append('')
L.append('All numbers are first-order sims or published figures. Every one still needs a real-world test. Do not put these numbers in claims. Inputs marked ASSUMED are guesses that need data.')
L.append('')
L.append('## What this answers')
L.append("You asked (, Dec 1 2026): \"Please run\" - sim a fix for each of the 42 items and show how much each gains, so we know which are worth a new filing. Every fix below comes from your own items and words (source shown). Ideas that are mine are kept out of this report; they sit in the sealed options file for you to accept or reject.")
L.append('')
L.append('## Counts')
for k in (NP, ST, NW, 'sealed (held for counsel review)'): L.append(f'- **{k}**: {cnt.get(k, 0)}')
L.append('')
L.append('Re-tag notes: 4 items were flagged by a sim about a different use (#64, #148, #172, #226). Their own ideas have no sim shortfall. Suggest moving #64, #148 and #172 to WAITING ON REAL TESTING, and #226 to AT LIMIT.')
L.append('')
L.append('## New provisional soon (big gain, new matter)')
L.append("1. **#378 Plug-in memory stick** - from 17.0x too much power for a DIMM slot to 0.21x (fits), by sizing the towers to the stick's own link speed (your  words: \"\"). #378 is in no filed packet. Open item: the interface chip's power is not modelled yet and must be added before filing.")
L.append("2. **Exhaust-heat lane on #260, #330, #331, #348** (with #379 heat split cell) - from 12.4% of exhaust heat back as electricity to 19.9% work-equivalent, and 73% of the heat put to some use, by running the cell's cold side warm and using the leftover heat as heat (your #106 \"\", , and #26 \"one feeds heat one power\", ). New matter because #379 is unfiled. #379 is already on counsel's Dec 7 list to check against #106 and #210 first.")
L.append('')
L.append('## Top gains')
L.append('| # | Item | Before | After | Gain | Call |')
L.append('|---|---|---|---|---|---|')
top = ['G26', 'G1', 'G2', 'G7', 'G22', 'G14', 'G23', 'G15', 'G8', 'G18', 'G17', 'G13']
for g in top:
    v = R[g]; h = H[g]
    L.append(f"| {', '.join('#%d' % n for n in v['rows'])} | {v['name']} | {h[0]} | {h[2]} | {h[3]} ({h[4]}) | {h[6]} |")
L.append('')
L.append('## Per-item results')
L.append('| # | Plain name | Now | Best fix (the source) | New figure | Gain | Physics-bound? | New matter? | Call |')
L.append('|---|---|---|---|---|---|---|---|---|')
for o in out:
    L.append(f"| {o['row']} | {o['name']} | {o['current']} | {o['best_fix']} | {o['new_figure']} | {o['gain_abs']} ({o['gain_pct']}) | {o['physics_bound']} | {o['new_matter']} | {o['recommendation']} |")
L.append('')
L.append('## Details by group (modes kept as tiers, C < M < P)')
for g, v in R.items:
    L.append(f"### {g}: {', '.join('#%d' % n for n in v['rows'])} - {v['name']}")
    L.append(f"- Measure: {v['metric']}")
    b = {k: vv for k, vv in v['before'].items if k != 'src'}
    L.append(f"- Now: {json.dumps(b, default=str)} (from `{v['before'].get('src', '')}`)")
    for m in v.get('modes', []):
        mm = {k: vv for k, vv in m.items if k not in ('tier', 'name')}
        L.append(f"- {m['tier']}: {m['name']} -> {json.dumps(mm, default=str)}")
    for extra in ('flex_sweep', 'breakeven_flex_share', 'ceiling', 'rows_table', 'fair_after', 'breakeven_power_usd_kWh'):
        if extra in v: L.append(f"- {extra.replace('_', ' ')}: {json.dumps(v[extra], default=str)}")
    L.append(f"- Method: {v['method']}")
    L.append(f"- Physics-bound: {v['physics_bound']}")
    L.append(f"- New matter: {v['new_matter']}")
    if v.get('mismatch'): L.append(f"- Tag note: {v['mismatch']}")
    if v.get('note_hold'): L.append(f"- Note: {v['note_hold']}")
    L.append(f"- Confidence: {H[g][5]}. Sim only; needs a real-world test.")
    L.append('')
L.append('### #318, #322')
L.append('Sealed (held for counsel review). Results are in the private file only.')
L.append('')
L.append('## Published values used')
for c in ['Hollow-core fibre 0.091 dB/km at 1550 nm: Petrovich et al., Nature Photonics (Sept 2025), doi 10.1038/s41566-025-01747-5 (best solid glass 0.14 dB/km, same paper).',
          'Guard diode 0.13 pF typical, 10 nA max leakage: TI TPD1E0B04 datasheet (Rev. C).',
          'SnSe ZT ~2.6 at 923 K (lab single crystal): Zhao et al., Nature 508, 373 (2014).',
          '100-layer optical disk shown: Zhao et al., Nature 626, 772 (2024).',
          'Daylight: direct sun ~32,000-100,000 lux; daylight not in direct sun ~10,000-25,000 lux (common reference tables, e.g. Wikipedia "Lux").',
          'Long-wave energy passing a depth step 4r/(1+r)^2: Lamb, Hydrodynamics (1932), s.176.',
          'All other inputs are the library figures already on file (STEP4-SIM-LIBRARY/simlib.py) with their own sources.']:
    L.append('- ' + c)
L.append('')
L.append('## Files')
L.append('- Report: IMPROVE-SIZING-.md / .pdf; rows: IMPROVE-SIZING-ROWS-.csv')
L.append('- Sims: scripts/s1_baseline.py (re-runs the flagged library sims), scripts/s2_fixes.py (fix sims), outputs/fixes.json, outputs/baseline_trigger_sims.json')
L.append('- Sealed: OPTIONAL-IMPLEMENTATIONS--SEALED.md (my options, not yours unless you accept); PRIVATE-HELD-ROWS-.md (#318, #322)')
open(D + 'IMPROVE-SIZING-.md', 'w').write('\n'.join(L) + '\n')
# ---------- sealed options (mine) ----------
S = ['# OPTIONAL IMPLEMENTATIONS -  - SEALED', 'SEALED. These are Project-tooling Bot implementation options, NOT the project\'s inventions. Each is an option that can be accept or reject. None is adopted. None goes into any filing, claim or outgoing message unless the owner accepts it in the words. Built Tue Dec 1, 2026 (PT).', '',
     '| ID | For item | Option (mine) | Sim figure (sim only) | Status |', '|---|---|---|---|---|',
     '| OI--1 | #225 diode lining | Wire the lining diodes as shunt guards from the line to ground (clamps), so no diode sits in series with the signal | 2.0% of a 1 V signal at 10 GHz with one 0.13 pF guard; 0% at DC | option - not adopted |',
     f"| OI--2 | #274 new structures | CFRP frame with ~30% of the skin as clear polycarbonate panels (instead of a whole clear airframe) | {R['G19']['sealed_option']['mass_vs_Al']}x aluminium panel mass (stiffness-matched) | option - not adopted |",
     f"| OI--3 | #285 / space capture family | Higher-Isp electric push (about 1,500 s) for the worst-case 1 km/s plane change | {R['G20']['sealed_option']['worst']} of 5 object classes at worst (was 0); slow (months) | option - not adopted |",
     '| OI--4 | #7/#81/#82/#97 prism route | Concrete relay layout: f/2 relay lens pair inside a 0.30 m x 0.04 m periscope, 3 side-by-side channels | 84 deg field, 77% light (mid) | option - not adopted (the words cover lens stacks / multiple prisms; this layout is mine) |',
     '| OI--5 | exhaust lane (#260/#330/#331/#348, with #379) | Cold-side set point of 80 C so the leftover heat is hot enough to use | 19.9% work-equivalent, 73% heat put to use (mid) | option - not adopted (the words cover using the heat; the set point is mine) |',
     '| OI--6 | capsule marks (#224 family) | Group size of 4,096 bits per capsule and an 80/20 short/long hop mix | 0.39% worst overhead | option - not adopted (parameters are mine) |',
     '| OI--7 | #378 memory stick | Interface chip choices on the stick stay as already sealed OI-M5 to OI-M7 (no change here) | not modelled | unchanged |', '']
open(D + 'OPTIONAL-IMPLEMENTATIONS--SEALED.md', 'w').write('\n'.join(S) + '\n')
# ---------- private held ----------
Pm = ['# PRIVATE - held rows #318, #322 ()', 'PRIVATE. Held for counsel (export / secrecy-order review). Do not share. Sim only.', '', '```', json.dumps(P, indent=1), '```',
      '', '- #318: curved floor modules ( words) remove the 13.4% floor gravity change of a 6-sided ring; ring size for 1 g is physics-bound. Call: STACK AT CONVERSION once counsel clears the held packet (no deadline set; unfiled).',
      '- #322: pass-through beats fill-then-send for bulk power by 5-18%; physics-bound (storage adds no energy). Call: NOT WORTH IT.']
open(D + 'PRIVATE-HELD-ROWS-.md', 'w').write('\n'.join(Pm) + '\n')
print(cnt)
