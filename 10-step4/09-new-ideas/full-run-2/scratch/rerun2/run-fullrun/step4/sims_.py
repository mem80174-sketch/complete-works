#!/usr/bin/env python3
""" full run: dedicated first-order sims/tests for Q55 (#378 sticks x Syldrun), Q-HEAT-SPLIT (#379 both heat types,
 heat-vs-cooling re-score for small and large items vs all-light / full-pipe top-vented stacking / jumping), #380, #381,
ion-steering mats screen. Labels: quote (public source, cited), derived (arithmetic on quotes), sim (model, ASSUMED inputs flagged).
No over-unity: every recovered figure is <= Carnot x heat in. Never put these figures in claims."""
import json, math, re
from pathlib import Path
OUT = Path('/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-fullrun-/step4')
R = []
def rec(name, serves, label, inputs, worst, mid, best, unit, notes, needs_bench=True):
    R.append(dict(sim=name, serves=serves, label=label, inputs=inputs, worst=worst, mid=mid, best=best, unit=unit, notes=notes,
                  needs_bench=needs_bench, over_unity=False, claim_use='never put these figures in claims'))

# ---------------- Q55: #378 plug-in memory stick, paths A/B/C, each with and without Syldrun ----------------
# quotes: DDR5 UDIMM 133.35 x 31.25 mm, 288-pin, 1.1 V (Micron guide Rev M 03/26); observed UDIMM 3.8-5.9 W (derived, 5 V x Micron IDD) [ s8]
# E3.S 25 W / E3.S 2T 40 W / E3.L 40 W / E3.L 2T 70 W initial slot power; 79.2 W connector max (SNIA SFF-TA-1008; KIOXIA); AIC 75+ W (SMART/Microchip CXL brief)
# the parts ( s8): 122.6 W (screen), 143 W (quote), 400 W (sim)
PARTS = {'worst': 400.0, 'mid': 143.0, 'best': 122.6}
SLOTS = {'A_DDR5_DIMM': (5.9, 'derived max observed UDIMM, 5 V x IDD7'), 'B_E3S': (25.0, 'quote SFF-TA-1008'), 'B_E3S_2T': (40.0, 'quote'), 'B_E3L_2T': (70.0, 'quote'),
         'B_EDSFF_connector_max': (79.2, 'quote, connector limit'), 'B_AIC_slot': (75.0, 'quote, 75+ W AIC')}
DUTY = {'worst': 1.0, 'mid': 0.7, 'best': 0.5}   # ASSUMED Syldrun power-gating average duty (no measured utilization;  control layer cannot exceed limits)
stick = {}
for slot, (W, src) in SLOTS.items:
    for syl in ('NOSYL', 'SYL'):
        cut = {c: round(PARTS[c] * (DUTY[c] if syl == 'SYL' else 1.0) / W, 1) for c in ('worst', 'mid', 'best')}
        stick[f'{slot}-{syl}'] = cut
        rec(f'sim_q55_stick_power_cut_{slot}_{syl}_', ['#378', 'Q55', '', 'HSTICK-' + slot[0] + ('-SYL' if syl == 'SYL' else '-NOSYL')],
            'derived (quote slot W, screen/quote/sim part W)' + ('; Syldrun duty ASSUMED' if syl == 'SYL' else ''),
            {'slot_W': W, 'slot_src': src, 'part_W': PARTS, 'syldrun_duty_ASSUMED': DUTY if syl == 'SYL' else None},
            cut['worst'], cut['mid'], cut['best'], 'x power cut needed to fit sustained slot budget (1.0 = fits)',
            'Syldrun lowers AVERAGE power by gating idle time; it cannot raise the slot limit or peak delivery (). Duty is ASSUMED, not measured.')
# path C: public DDR5 stick unchanged + the towers on the CPU/GPU package -> stick fits by definition (power lives on the package)
rec('sim_q55_stick_C_fit_', ['#378', 'Q55', 'HSTICK-C-SYL', 'HSTICK-C-NOSYL'], 'derived', {'note': 'stick itself is an unchanged public DDR5 module'}, 1.0, 1.0, 1.0,
    'x power cut on the stick (1.0 = fits as-is)', 'Fits as-is because the stick is public; the towers sit on the package (PRODUCT-LADDER s19 / sealed OI-M2). Not the store on the DIMM bus. With Syldrun: prefetch/placement between DIMM and on-package towers (needs bench).', needs_bench=True)
# board area (derived): DIMM 133.35x31.25=4167 mm2; E3.S 76x112.75=8569; E3.L 76x142.2=10807; AIC FHFL 167x312=52104; tower footprint 172.9 mm2 (sim)
AREA = {'A_DDR5_DIMM': 133.35 * 31.25, 'B_E3S': 76 * 112.75, 'B_E3L': 76 * 142.2, 'B_AIC_HHHL': 111 * 167, 'B_AIC_FHFL': 167 * 312}
TOWER = 172.9
area_fit = {k: int(v // TOWER) for k, v in AREA.items}
rec('sim_q55_stick_area_towers_', ['#378', 'Q55'], 'derived (quote outlines; tower footprint sim)', {'areas_mm2': {k: round(v, 1) for k, v in AREA.items}, 'tower_mm2_sim': TOWER},
    area_fit['A_DDR5_DIMM'], area_fit['B_E3L'], area_fit['B_AIC_FHFL'], 'max tower footprints by bare board area (one face, no PHY/PMIC/routing)',
    'Upper bound only: ignores PHY, PMIC, routing, keep-outs, and height (tower height is not modelled -> needs_sim). E3.S thickness 7.5 / 16.8 mm (2T) and DIMM height 31.25 mm are quotes.')
# link bandwidth ceilings (quote/derived): PCIe Gen5 32 GT/s ~3.94 GB/s per lane per direction -> x8 ~31.5, x16 ~63 GB/s; DDR5-5600 64-bit ~44.8 GB/s per DIMM (derived)
rec('sim_q55_stick_link_ceiling_', ['#378', 'Q55'], 'derived (public PCIe 5.0 / DDR5 rates)', {'pcie5_lane_GBps': 3.94, 'ddr5_5600_GBps': 44.8},
    31.5, 44.8, 63.0, 'GB/s per stick link ceiling (B x8 / A DDR5-5600 / B x16)',
    'Every stick path is link-limited far below the on-package TB/s figures; a stick is a capacity / buyer-option tier (C), not a bandwidth tier. Syldrun can raise link utilization toward the ceiling, never above it.')

# ---------------- Q-HEAT-SPLIT / #379: both heat types equally ( card) ----------------
def carnot(th, tc=25.0): return 1 - (tc + 273.15) / (th + 273.15)
def te_eff(th, zt, tc=25.0):
    Th, Tc = th + 273.15, tc + 273.15; m = math.sqrt(1 + zt); return carnot(th, tc) * (m - 1) / (m + Tc / Th)
HEAT = {'chip_rack': {'worst': 40.0, 'mid': 70.0, 'best': 100.0}, 'engine_exhaust': {'worst': 250.0, 'mid': 400.0, 'best': 600.0}}
ZT = {'worst': 0.5, 'mid': 1.0, 'best': 1.5}   # public typical range for bulk thermoelectrics (Bi2Te3 ~1); ASSUMED per case
heat_tab = {}
for ht, T in HEAT.items:
    car = {c: round(100 * carnot(T[c]), 2) for c in T}; te = {c: round(100 * te_eff(T[c], ZT[c]), 2) for c in T}
    heat_tab[ht] = {'carnot_pct': car, 'te_pct': te}
    rec(f'sim_q379_carnot_{ht}_', ['#379', 'Q-HEAT-SPLIT', 'HHEATGATE1', '', ' card'], 'derived (Carnot, cold side 25 C)', {'T_hot_C': T},
        car['worst'], car['mid'], car['best'], '% Carnot ceiling heat->work', 'Hard ceiling. Nothing recovers more than this fraction of heat in.')
    rec(f'sim_q379_te_{ht}_', ['#379', 'Q-HEAT-SPLIT', 'HHEATGATE1'], 'sim (TE formula; ZT 0.5/1.0/1.5 ASSUMED from public typical range)', {'T_hot_C': T, 'ZT': ZT},
        te['worst'], te['mid'], te['best'], '% heat->electric (thermoelectric skin)', 'Cross-check:  FIT-MAP quotes off-the-shelf Bi2Te3 1.6% at dT 35 K, 2.3% at 55 K, 3.0% at 75 K; thermally regenerative cell 3.7-5.7% (10-60 C, lab).')
#  rule: small vs large, recovered vs fixed overhead; breakeven heat load; and re-score threshold for items under the best
FIXED_W = {'worst': 50.0, 'mid': 20.0, 'best': 5.0}  # ASSUMED fixed overhead of recovery hardware (pump share, control, conversion electronics)
LOADS = {'small_device_0.1kW': 100.0, 'laptop_0.15kW': 150.0, 'rack_40kW_ASSUMED': 40000.0, 'site_1MW_ASSUMED': 1.0e6}
rescore = {}
for ht in HEAT:
    for c in ('worst', 'mid', 'best'):
        eta = te_eff(HEAT[ht][c], ZT[c])
        be = FIXED_W[c] / eta
        rescore[f'{ht}_{c}'] = {'eta_pct': round(100 * eta, 2), 'breakeven_heat_W': round(be, 0),
                                'net_pct_of_heat': {k: round(100 * (eta * q - FIXED_W[c]) / q, 3) for k, q in LOADS.items}}
    r = rescore
    rec(f'sim_q379_breakeven_{ht}_', ['#379', 'HHEATCOOL1', ''], 'sim (ASSUMED fixed overhead 50/20/5 W; TE eta above)', {'fixed_W': FIXED_W},
        r[f'{ht}_worst']['breakeven_heat_W'], r[f'{ht}_mid']['breakeven_heat_W'], r[f'{ht}_best']['breakeven_heat_W'], 'W heat load needed before recovery pays its own overhead',
        'Supports : larger, steadier heat sources clear the fixed overhead; small devices often do not. Net gain is still capped by Carnot.')
# paths (): all-light path, full-pipe top-vented full stacking, jumping for traffic -> modelled as heat-source lanes, not new numbers
# all-light: less resistive heat (lower Q, lower T) ; full-pipe top-vented stacking: collects heat at the top -> higher outlet T (chimney) ; jumping: fewer hops -> lower Q
PATHS = {'all_light_path': {'dT_outlet_K': (0, 5, 10), 'note': 'less electrical heat; lower Q; recovery lane small'},
         'full_pipe_top_vented_stacking': {'dT_outlet_K': (5, 15, 30), 'note': 'stack outlet hotter than single-level (ASSUMED +5/15/30 K)'},
         'jumping_for_traffic': {'dT_outlet_K': (0, 3, 6), 'note': 'fewer hops, lower Q'}}
path_tab = {}
for p, d in PATHS.items:
    vals = [round(100 * te_eff(70.0 + dT, ZT['mid']), 2) for dT in d['dT_outlet_K']]
    path_tab[p] = vals
    rec(f'sim_q379_path_{p}_', ['#379', 'HHEATCOOL1', ''], 'sim (chip-rack mid 70 C + ASSUMED outlet rise; ZT 1.0)', {'dT_outlet_K_ASSUMED': d['dT_outlet_K']},
        vals[0], vals[1], vals[2], '% heat->electric at the path outlet', d['note'] + '. Ranking of paths for recovery: top-vented stacking > all-light ~ jumping; but all-light and jumping cut heat at source, which beats recovering it (energy not made is not lost).')
# re-score rule for items under the best: an item that trails the best by g (fraction of energy per unit work) can tie only if net recovery fraction >= g
rec('sim_q379_rescore_threshold_', ['#379', 'HHEATCOOL1', '', 'Q20'], 'derived', {'rule': 'tie if net_recovery_fraction >= energy gap fraction'},
    rescore['chip_rack_worst']['net_pct_of_heat']['rack_40kW_ASSUMED'], rescore['chip_rack_mid']['net_pct_of_heat']['rack_40kW_ASSUMED'], rescore['engine_exhaust_best']['net_pct_of_heat']['site_1MW_ASSUMED'],
    '% max energy-gap an under-the-best item can close (chip rack worst/mid, exhaust site best)',
    'Chip/rack heat closes only gaps of a few percent; engine/exhaust heat can close larger gaps. Items under the best by more than this stay under (but may be a new lane / coverage, kept as tiers).')

# ---------------- #380 Rubik's-cube rooms and #381 new magnetism: pointers to registered runs (no new numbers) ----------------
rec('sim_q380_cube_rooms_pointer_', ['#380', '', ''], 'pointer', {'run': 'run-cube-all-cuda-crush-'}, None, None, None, 'see registered run', 'Re-used; no new figure invented. Room scavenger heat lane from #379 added as a mode (chip-rack heat only, C tier).')
rec('sim_q381_altermag_pointer_', ['#381', '', '', 'HMAGGATE1'], 'pointer', {'run': 'run-altermag-c2c-'}, None, None, None, 'see registered run',
    'No public work found where altermagnetism steers ion motion (). Magneto-ionics (field/ion coupling) is public research. Long shot, needs_bench.')

OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'SIM-RESULTS-.json').write_text(json.dumps(dict(sims=R, stick=stick, area_fit=area_fit, heat=heat_tab, rescore=rescore, paths=path_tab), indent=1))
(OUT / 'SIM-RESULTS-.json').chmod(0o600)
print('n_sims', len(R)); print(json.dumps(stick)); print(json.dumps(heat_tab)); print(json.dumps({k: (v['eta_pct'], v['breakeven_heat_W'], v['net_pct_of_heat']) for k, v in rescore.items})); print(path_tab, area_fit)
