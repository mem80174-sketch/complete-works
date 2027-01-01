"""Three-tier interconnect tests, t04. Run from tests/t04: python3 034-three-tier-interconnect/interconnect_test.py
Link energy per bit = switching energy of the wire (activity x C x V^2 x length) + transmitter/receiver overhead
+ repeater energy. Delay = flight or RC delay + circuit latency. All computed from the inputs below."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
IN = json.load(open(os.path.join(HERE, 'inputs.json')))
OUT = {}
C0 = 299792458.0

def wire(L_mm, w):
    # distributed RC line, length L. Repeated optimally if longer than one repeater segment.
    c = w['C_pF_mm']*1e-12*L_mm*1e3/1e3  # F, C_pF_mm * L_mm * 1e-12
    r = w['R_ohm_mm']*L_mm
    E_sw = IN['activity']*c*w['V']**2*1e15  # fJ
    n_rep = max(0, math.ceil(L_mm/w['repeater_segment_mm']) - 1)
    E_rep = n_rep*w['repeater_fJ']
    if n_rep == 0:
        t = 0.38*r*c*1e12 + w['driver_ps']  # ps, 0.38 RC for 50 percent delay of a distributed line
    else:
        seg = L_mm/(n_rep+1)
        t = (n_rep+1)*(0.38*w['R_ohm_mm']*seg*w['C_pF_mm']*1e-12*seg*1e12 + w['repeater_ps']) + w['driver_ps']
    return dict(E_fJ=E_sw + E_rep, t_ps=t, n_rep=n_rep, E_switch_fJ=E_sw)

def optical(L_mm, o, n_group=1.5):
    return dict(E_fJ=o['overhead_fJ'] + o['prop_fJ_mm']*L_mm, t_ps=o['latency_ps'] + L_mm*1e-3/(C0/n_group)*1e12)

def wireless(L_mm, wl, n=1.0):
    return dict(E_fJ=wl['overhead_fJ'] + wl['prop_fJ_mm']*L_mm, t_ps=wl['latency_ps'] + L_mm*1e-3/(C0/n)*1e12)

# validation: wire switching energy for 1 mm, 0.2 pF/mm, 0.7 V, activity 0.5 = 0.5*0.2e-12*0.49*1e15 fJ
chk = wire(1.0, IN['copper_on_chip'])
OUT['validation'] = dict(wire_switch_1mm_fJ=chk['E_switch_fJ'], hand_value=0.5*0.2e-12*0.7**2*1e15,
    light_in_glass_ps_per_mm=1e-3/(C0/1.5)*1e12, rc_limit_note='delay grows with L^2 without repeaters, checked below')
d1 = wire(0.5, dict(IN['copper_on_chip'], repeater_segment_mm=1e9)); d2 = wire(1.0, dict(IN['copper_on_chip'], repeater_segment_mm=1e9))
OUT['validation']['rc_delay_ratio_1mm_to_0.5mm_no_repeaters'] = (d2['t_ps']-IN['copper_on_chip']['driver_ps'])/(d1['t_ps']-IN['copper_on_chip']['driver_ps'])

L_list = [0.01, 0.05, 0.1, 0.5, 1, 2, 5, 10, 20, 50, 100, 300]
rows = []
cu = IN['copper_on_chip']; pk = IN['copper_package']
for L in L_list:
    row = dict(L_mm=L)
    row['copper_on_chip'] = wire(L, cu)
    row['copper_package'] = wire(L, pk)
    row['cpo_optical'] = optical(L, IN['cpo'])
    row['his_optical_lowoverhead'] = optical(L, IN['his_optical_assumed'])
    row['wireless'] = wireless(L, IN['wireless'])
    rows.append(row)
OUT['links'] = rows

# crossover distances: copper energy = optical energy
def crossover(wf, of):
    lo, hi = 1e-4, 1e5
    f = lambda L: wf(L)['E_fJ'] - of(L)['E_fJ']
    if f(hi) < 0: return None
    if f(lo) > 0: return 0.0
    for _ in range(200):
        m = math.sqrt(lo*hi)
        if f(m) < 0: lo = m
        else: hi = m
    return math.sqrt(lo*hi)
cr = {}
cr['on_chip_copper_vs_cpo'] = crossover(lambda L: wire(L, cu), lambda L: optical(L, IN['cpo']))
cr['package_copper_vs_cpo'] = crossover(lambda L: wire(L, pk), lambda L: optical(L, IN['cpo']))
cr['on_chip_copper_vs_his_optical_assumed'] = crossover(lambda L: wire(L, cu), lambda L: optical(L, IN['his_optical_assumed']))
cr['on_chip_copper_vs_wireless'] = crossover(lambda L: wire(L, cu), lambda L: wireless(L, IN['wireless']))
# break-even optical overhead (conversion energy) for optics to beat on-chip copper at distance L
be = {}
for L in (1, 5, 10, 20, 50):
    be[f'optical_overhead_fJ_to_beat_on_chip_copper_at_{L}mm'] = wire(L, cu)['E_fJ'] - IN['cpo']['prop_fJ_mm']*L
    be[f'optical_overhead_fJ_to_beat_package_copper_at_{L}mm'] = wire(L, pk)['E_fJ'] - IN['cpo']['prop_fJ_mm']*L
    be[f'wireless_overhead_fJ_to_beat_on_chip_copper_at_{L}mm'] = wire(L, cu)['E_fJ']
# strong electrical baselines: short-reach die-to-die PHY and long-reach SerDes, overhead plus wire energy
def phy(L_mm, overhead_fJ, w):
    x = wire(L_mm, w); return dict(E_fJ=overhead_fJ + x['E_fJ'], t_ps=x['t_ps'] + IN['phy_latency_ps'])
for row in rows:
    row['short_reach_phy'] = phy(row['L_mm'], IN['short_reach_phy_fJ'], pk)
    row['long_reach_serdes'] = phy(row['L_mm'], IN['long_reach_serdes_fJ'], pk)
cr_phy = {}
cr_phy['short_reach_phy_vs_cpo'] = crossover(lambda L: phy(L, IN['short_reach_phy_fJ'], pk), lambda L: optical(L, IN['cpo']))
cr_phy['long_reach_serdes_vs_cpo'] = crossover(lambda L: phy(L, IN['long_reach_serdes_fJ'], pk), lambda L: optical(L, IN['cpo']))
cr_phy['short_reach_phy_vs_his_optical_assumed'] = crossover(lambda L: phy(L, IN['short_reach_phy_fJ'], pk), lambda L: optical(L, IN['his_optical_assumed']))
cr_phy['long_reach_serdes_vs_wireless'] = crossover(lambda L: phy(L, IN['long_reach_serdes_fJ'], pk), lambda L: wireless(L, IN['wireless']))
OUT['crossovers_with_phy_mm'] = cr_phy
strong = []
for row in rows:
    L = row['L_mm']
    base = min(row['copper_on_chip']['E_fJ'], row['short_reach_phy']['E_fJ'], row['long_reach_serdes']['E_fJ'], row['cpo_optical']['E_fJ'])
    his_cpo = min(base, row['wireless']['E_fJ'])
    his_opt = min(row['copper_on_chip']['E_fJ'], row['his_optical_lowoverhead']['E_fJ'], row['wireless']['E_fJ'])
    strong.append(dict(L_mm=L, baseline_strongest_electrical_plus_cpo=base, his_mix_cpo_optics_plus_wireless=his_cpo,
        his_mix_with_assumed_optical=his_opt, short_reach_phy=row['short_reach_phy']['E_fJ'], serdes=row['long_reach_serdes']['E_fJ']))
OUT['strong_baseline_mix'] = strong

OUT['crossovers_mm'] = cr
OUT['break_even'] = be

# three-tier mix: per hop choose lowest energy among copper, optical, wireless; baseline chooses lowest of copper and CPO
mix = []
for L in L_list:
    c = wire(L, cu)['E_fJ']; o = optical(L, IN['cpo'])['E_fJ']; w = wireless(L, IN['wireless'])['E_fJ']
    oh = optical(L, IN['his_optical_assumed'])['E_fJ']
    mix.append(dict(L_mm=L, baseline_best=min(c, o), his_three_tier_with_cpo_optics=min(c, o, w),
                    his_three_tier_with_assumed_optical=min(c, oh, w), copper=c, cpo=o, wireless=w))
OUT['three_tier_mix'] = mix

# wireless hop past: detour. A blocked straight path of length L must route around an obstacle of width Wd.
hop = []
for L in (1, 5, 10, 50):
    for Wd in (1, 5, 20):
        detour = L + 2*Wd  # around the obstacle and back
        direct_cu = wire(detour, cu)
        wl = wireless(L, IN['wireless'])
        hop.append(dict(L_mm=L, obstacle_mm=Wd, detour_copper_ps=direct_cu['t_ps'], detour_copper_fJ=direct_cu['E_fJ'],
                        wireless_ps=wl['t_ps'], wireless_fJ=wl['E_fJ']))
OUT['wireless_hop_past'] = hop

# earlier distance-based paths (Nov 21-22): solids for short, beamed light or radio for long. Same physics as the mix without cladding.
OUT['earlier_distance_paths_note'] = 'Same link choices as the three-tier mix: solid short paths are copper, beamed long paths are optical or radio. Results equal the mix rows.'

# cladding: copper resistance rises 0.393 percent per K. Wire temperature rise = I^2 R_wire * R_thermal_to_sink.
# Model a local wire segment carrying a signal current; cladding changes the thermal resistance from wire to the surrounding sink.
clad = {}
def rth_coated(r_w, t_coat, k_coat, t_diel, k_diel, h_out):
    # cylindrical: wire radius r_w, coat thickness t_coat, then dielectric to a sink; per metre
    a = r_w; b = r_w + t_coat; c = b + t_diel
    return math.log(b/a)/(2*math.pi*k_coat) + math.log(c/b)/(2*math.pi*k_diel) + 1/(2*math.pi*c*h_out)
rw = 0.5e-6; td = 1e-6
for kcoat, name in ((0.2, 'gel_0.2'), (0.6, 'gel_0.6'), (2.0, 'gel_2.0'), (1.4, 'oxide_1.4_reference'), (400, 'copper_fill_400')):
    R = rth_coated(rw, 0.5e-6, kcoat, td, 1.4, 1e4)
    clad[name] = dict(Rth_K_m_per_W=R)
ref = clad['oxide_1.4_reference']['Rth_K_m_per_W']
# temperature rise proportional to Rth for the same Joule heat; resistance change = 0.00393 * dT
for name in list(clad):
    clad[name]['Rth_ratio_to_oxide'] = clad[name]['Rth_K_m_per_W']/ref
# break-even cladding conductivity: equal Rth to oxide reference
lo, hi = 0.01, 1000
for _ in range(200):
    m = math.sqrt(lo*hi)
    if rth_coated(rw, 0.5e-6, m, td, 1.4, 1e4) > ref: lo = m
    else: hi = m
clad['break_even_cladding_k_W_mK'] = math.sqrt(lo*hi)
# capacitance: energy scales with dielectric constant of the material around the wire
clad['energy_ratio_if_surround_eps'] = {f'eps{e}': e/3.9 for e in (2.0, 2.7, 3.9, 5.0, 10)}
clad['note'] = 'Silicone gels have relative permittivity about 2.7 to 3.3 (public), below oxide 3.9, but low-k dielectrics at 2.4 to 2.7 are already used on chip.'
OUT['cladding'] = clad

# compact payloads: apply equally to both sides
OUT['compact_payload_note'] = 'Compact negative-exponent payloads cut bits on the path. Any link can carry them, so they are applied to both sides and do not change the ranking between link types.'

json.dump(OUT, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
print(json.dumps(OUT['validation'], indent=1)); print(json.dumps(cr, indent=1)); print(json.dumps(be, indent=1))
for r in rows:
    print(r['L_mm'], 'cu %.4g fJ %.4g ps' % (r['copper_on_chip']['E_fJ'], r['copper_on_chip']['t_ps']), 'pkg %.4g' % r['copper_package']['E_fJ'],
          'cpo %.4g fJ %.4g ps' % (r['cpo_optical']['E_fJ'], r['cpo_optical']['t_ps']), 'wl %.4g fJ %.4g ps' % (r['wireless']['E_fJ'], r['wireless']['t_ps']))
print(json.dumps(mix, indent=0))
for h in hop: print(h)
print(json.dumps(clad, indent=1))
print(json.dumps(cr_phy, indent=1))
for x in strong: print(x)
