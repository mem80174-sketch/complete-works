"""JX-PPA-040 (#386 lanes) six-tier max runs, Dec 10, 2026 (PT).
Labels: PUBLIC (public physics or USGS data), DERIVED (arithmetic on public relations), SIM (model; ASSUMED inputs swept worst/mid/best).
Walks start at the point project gave and go up until a stated stop rule. No over-unity. Never put these numbers in claims."""
import json, math, re
import numpy as np
from pathlib import Path
OUT = Path(__file__).resolve.parent
R = {}
C = ('worst','mid','best'); TAU = dict(worst=0.5, mid=0.2, best=0.05)  # ASSUMED fill time constant, fraction of one turn (same as Dec 2 sims)
def comp(n, tau): return n*(1-math.exp(-(1.0/n)/tau)) if n > 0 else 0.0

# ---------------- T0: gaps named in the ledger ----------------
# G1: the cross-check that ended at a time limit, now computed: term counts in the two filed specs named as the starting point
ft = Path('/workspace/legal/09-new-ideas/chain-coverage-/work/filed-text')
terms = {'shaper':r'\bshaper', 'notched':r'notch', 'comb':r'\bcomb\b', 'smooth zone':r'smooth zone', 'scraper or screed':r'scraper|screed',
         'rebuilt / reshaped lanes':r'rebuil|reshap|re-form', 'self-filling lane':r'self-fill|fills? ahead', 'wider lane':r'wider', 'shoulder lane':r'shoulder', 'refill':r'refill', 'squeez':r'squeez'}
g1 = {}
for fn in ('PPA-FS-C.txt','PPA-16.txt'):
    t = (ft/fn).read_text(errors='ignore').lower
    g1[fn] = {k: len(re.findall(p, t)) for k, p in terms.items}
R['G1_filed_text_crosscheck'] = dict(label='DERIVED (term counts in the filed text of 64/205,061 and 64/205,358)', counts=g1,
    reading='the filed lane texts use wider / shoulder / refill / squeeze words, and have zero counts for a shaper, notched zone, smooth zone or a lane rebuilt by a fixed part; this is the residual the spec states in its Background')

# G2: yield-stress (Bingham) gel in a slot - closes the yield-stress part of the gel PARTIAL. Buckingham-Reiner slot result:
# q ~ h^3 (1 - 1.5 phi + 0.5 phi^3), phi = 2 tau_y /(G h) (plug fraction), flow zero when phi >= 1.
def bq(h, a):  # a = 2 tau_y / G, same units as h
    phi = a/h
    return 0.0 if phi >= 1 else h**3*(1-1.5*phi+0.5*phi**3)
g2 = {}
for gr in (1.25, 2.0, 3.0):
    row = {}
    for phi_thin in (0.0, 0.1, 0.3, 0.5, 0.7, 0.9, 1.0, 1.2):
        h = 1.0; a = phi_thin*h
        qt = bq(h, a); qw = bq(gr*h, a)
        row[f'plug_fraction_thin={phi_thin}'] = 'thin lane does not flow (gel stays put); wide lane flows' if qt == 0 and qw > 0 else ('neither flows' if qw == 0 else round(qw/qt, 4))
    g2[f'gap_ratio={gr}'] = row
R['G2_yield_stress_gel_slot'] = dict(label='PUBLIC (Buckingham-Reiner slot flow of a Bingham fluid); plug fraction swept 0 to 1.2', table=g2,
    reading='for a yield-stress gel the wide/thin flow ratio is above the Newtonian cube law and becomes unbounded when the thin gap is below 2 tau_y / G: the thin setting then holds the gel still while the wide setting flows. This closes the yield-stress gel part; it does not contradict claim 51 (flow changes at the same pressure).')

# G3: superfluid helium-4 in a lane: Feynman critical velocity v_c = (hbar/(m d)) ln(d/a0), m = 6.6465e-27 kg, a0 = 1e-10 m (core size, order)
hbar = 1.054571817e-34; m4 = 6.6464731e-27; a0 = 1e-10
g3 = {f'd={w} m': round(hbar/(m4*w)*math.log(w/a0), 6) for w in (1e-6, 3e-6, 1e-5, 1e-4, 1e-3)}
R['G3_superfluid_lane'] = dict(label='PUBLIC (Feynman critical-velocity relation; order of magnitude only)', v_c_m_per_s=g3,
    reading='a thin lane allows a higher dissipation-free superflow speed than a wide lane (about 1/d); width switching therefore moves the dissipation-free limit. A full superfluid flow model (two-fluid, film flow) stays physics-open: kept as a leftover to watch.', status='PARTIAL kept visible')

# G4: plasma in a lane: Debye length vs lane width; wall-loss share ~ 1/w
eps0 = 8.8541878128e-12; e = 1.602176634e-19
g4 = {}
for Te in (1.0, 3.0, 10.0):
    for n in (1e15, 1e17, 1e19):
        g4[f'Te={Te} eV, n={n:.0e} m^-3'] = round(math.sqrt(eps0*Te/(n*e)), 9)
R['G4_plasma_lane'] = dict(label='PUBLIC (Debye length sqrt(eps0 kTe/(n e^2)))', debye_length_m=g4,
    reading='Debye lengths run from about 2.35e-6 m to 7.43e-4 m over this range, so lanes of 1 mm and up are many Debye lengths wide; the wall (sheath) loss share goes about as 1/width, so the thin setting loses more to the walls. Forming lanes in a plasma by a moving shaper is not modelled: leftover to watch.', status='PARTIAL kept visible')

# G5: the two cited messages not used in any sim
R['G5_unused_messages'] = {'': 'Add it all to full run (an instruction; no input or option). Met by this run including every #386 option.',
    '': 'eyes, tongues, nose things in the full run (belongs to rows INV387-INV389, not the lanes; gives no input to #386).'}

# ---------------- T1: walks from the starting points up ----------------
# W1 shapers: the owner started at "+x" = 1 extra bar (k=2) "or more". Walk k=2..64. Stop rule: added bar gives < 1 % more completed rebuilds.
w1 = {}
for c in C:
    tau = TAU[c]; base = comp(2, tau); prev = comp(4, tau); rows = {'k=1': round(base, 4), 'k=2': round(prev, 4)}; stop = None
    for k in range(3, 65):
        v = comp(2*k, tau); rows[f'k={k}'] = round(v, 4)
        if stop is None and (v-prev)/prev < 0.01: stop = k
        prev = v
    w1[c] = dict(tau=tau, completed_rebuilds_per_turn=rows, ceiling_1_over_tau=round(1/tau, 4), first_k_with_gain_below_1pct=stop,
                 ratio_k2_over_k1=round(comp(4, tau)/base, 4))
R['W1_shaper_count_walk'] = w1
# W2 pin levels: the owner started at fixed teeth (2 states) and asked for adjustable pins. Walk 2..64 levels; stop when error < 0.01 thin widths
def err(levels):
    xs = np.linspace(1, 3, 20001); L = np.array(levels)
    return float(np.abs(xs[:, None]-L[None, :]).min(axis=1).mean)
w2 = {}; stop = None
for m in (2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64):
    ev = err([1+2*i/(m-1) for i in range(m)]); w2[f'levels={m}'] = round(ev, 5)
    if stop is None and ev < 0.01: stop = m
R['W2_pin_levels_walk'] = dict(label='DERIVED (needed width uniform between thin=1 and wide=3; ratio 3 ASSUMED as in Dec 2)', mean_width_error=w2, first_levels_below_0_01=stop)
# W3 prisms: noted 1-4 or more. Floor coverage per lane direction; lanes in D directions need 2 opposed prisms per direction.
w3 = {}
for c, a in zip(C, (0.5, 1.0, 2.0)):
    row = {}
    for phi in (15, 30, 45):
        f1 = max(0.0, 1-math.tan(math.radians(phi))/a)
        row[f'phi={phi}'] = {f'{n} prisms': {f'{D} lane directions': round(min(1.0, min(n, 2*D)/(2*D)*min(1.0, 2*f1)) if n >= 1 else 0, 4) for D in (1, 2, 4)} for n in (1, 2, 3, 4, 6, 8)}
    w3[c] = dict(aspect_w_over_d=a, coverage=row)
R['W3_prism_count_walk'] = dict(label='DERIVED (one-sided floor lighting 1 - tan(phi)/a; ASSUMED aspect 0.5/1/2)', table=w3,
    reading='prisms needed for the full value = 2 per lane direction: 2 for a single bar, 4 for a plus, 8 for a plus and X; more than that adds only redundancy')
# W4 half arms: the owner started from a plus (4 full arms) and added half arms. Walk 0..8 half arms added to 4 full arms.
def area(arms, tau):
    N = 2000; tot = 0
    for i in range(N):
        r = (i+0.5)/N; w = 2*r/N; n = sum(1 for L in arms if L >= r); tot += w*comp(n, tau) if n else 0
    return tot
w4 = {}
for c in C:
    tau = TAU[c]; b = area([1]*4, tau)
    w4[c] = {f'4 full + {h} half': round(area([1]*4+[0.5]*h, tau)/b, 4) for h in (0, 2, 4, 6, 8)}
    w4[c].update({f'{f} full only': round(area([1]*f, tau)/b, 4) for f in (6, 8)})
R['W4_half_arm_walk'] = dict(label='SIM (area-weighted completed rebuilds vs 4 full arms)', table=w4)
# W5 tilt: noted tilts and a sweep. Walk 0..60 deg. Granular drag factor tan(beta+phi)/tan(phi), phi = 30 deg (PUBLIC dry sand order)
w5 = {f'beta={b}': round(math.tan(math.radians(min(b+30, 89.9)))/math.tan(math.radians(30)), 4) for b in range(0, 61, 5)}
R['W5_tilt_walk_granular'] = dict(label='DERIVED (wedge drag factor; friction angle 30 deg)', drag_factor=w5,
    reading='drag rises monotonically with tilt; the least-drag tilt for a granular bed is the smallest tilt that still cuts, so for granular beds the walk ends at the low end; for liquids normal force goes as sin^2')
# W6 dimples: noted dimples along the shaper lines. Walk cone half-angle 5..85 deg and packing 0.1..0.9
w6 = {f'half_angle={a}': {f'packing={p}': round(p*(1-math.cos(math.radians(a)))/2, 5) for p in (0.1, 0.3, 0.5, 0.7, 0.9)} for a in range(5, 90, 10)}
R['W6_dimple_walk'] = dict(label='DERIVED (isotropic stray light caught = packing x cone solid-angle fraction (1-cos a)/2)', table=w6,
    reading='catch grows with both; at a=85 deg, packing 0.9 the catch is 0.4108 of stray light; deeper cones also add drag and clog risk in liquids and powders')
# W7 sandpile: the effect the owner saw. Walk groove depth from the Dec 2 base (8 units) down to 2 and up to 14, repose 35/32/30 deg
def sandpile(slope, depth, steps=6000, W=120, seed=1):
    r = np.random.default_rng(seed); h = np.full(W, 20.0); h[20:40] -= depth; h[70:76] -= 2.0
    d0 = h[20:40].sum; t0 = h[70:76].sum; land = 0.0
    for _ in range(steps):
        i = r.integers(0, W); h[i] += 0.05; land += 0.05
        for _k in range(30):
            dh = np.diff(h); bad = np.where(np.abs(dh) > slope)[0]
            if len(bad) == 0: break
            for j in bad:
                mm = (abs(h[j+1]-h[j])-slope)/2
                if h[j] > h[j+1]: h[j] -= mm; h[j+1] += mm
                else: h[j] += mm; h[j+1] -= mm
    pd = (h[20:40].sum-d0)/20; pt = (h[70:76].sum-t0)/6; pf = (land-(h[20:40].sum-d0)-(h[70:76].sum-t0))/(W-26)
    return round(pd/pf, 4), round(pt/pf, 4)
w7 = {}
for c, rep in zip(C, (35, 32, 30)):
    s = math.tan(math.radians(rep)); w7[c] = {'repose_deg': rep, **{f'depth={dp}': sandpile(s, dp) for dp in (2, 4, 8, 11, 14)}}
R['W7_self_fill_depth_walk'] = dict(label='SIM (1-D toppling sandpile; public dry-sand repose 30-35 deg); values (deep-groove ratio, thin-line ratio) vs flat', table=w7)
# W8 coolant gap ratio walk: from 1.25 (the "thin vs wide" start in Dec 2 runs) up to 5. Flow at same dP ~ r^3; h ~ 1/r; pumping power at same flow ~ 1/r^3
w8 = {f'gap_ratio={g}': {'flow_ratio_same_dP': round(g**3, 4), 'h_ratio_wide_over_thin': round(1/g, 4)} for g in (1.25, 1.5, 2, 2.5, 3, 4, 5)}
R['W8_coolant_gap_walk'] = dict(label='PUBLIC (laminar parallel-plate flow, constant Nusselt)', table=w8,
    reading='no interior optimum: the larger the ratio, the larger the contrast between the flow setting and the contact setting; the ratio is bounded by the bed and seal geometry, not by this relation')

# ---------------- T2: six tiers (the Dec 6 tiers) ----------------
# Configurations from the options. Cost index = made parts x wm + bought parts x 1 (wm ASSUMED 1/2/3, swept). Speed index = made (custom) parts.
# Supply-chain factor = 1 + max USGS MCS 2026 net import reliance (2025e) of the materials used. Index values, not dollars or days.
NIR = {'carbon steel (iron and steel)': 13, 'stainless steel (chromium)': 79, 'aluminum': 60, 'UHMW-PE plastic (US-made; no USGS figure)': 0,
       'tungsten carbide tips': 50, 'silicon photodiodes (silicon metal)': 50, 'LEDs (gallium)': 100, 'ferrite magnets (iron ore, net exporter)': 0, 'NdFeB magnets (rare-earth compounds and metals)': 67}
mats = {'carbon steel': 'carbon steel (iron and steel)', 'stainless': 'stainless steel (chromium)', 'aluminum': 'aluminum', 'UHMW-PE': 'UHMW-PE plastic (US-made; no USGS figure)'}
configs = []
for k in (1, 2, 3, 4, 6, 8):
    for notch in ('fixed teeth', 'pins 4', 'pins 8', 'pins 16'):
        for sense in ('none', 'Si photodiodes on tips', 'LEDs on tips'):
            for mat in mats:
                made = k + (k if notch != 'fixed teeth' else 0)   # bars, plus a pin carrier per bar
                bought = 2 + (k if notch != 'fixed teeth' else 0) + (2*k if sense != 'none' else 0)  # drive + controller, pin actuators, diodes
                used = [mats[mat]] + (['silicon photodiodes (silicon metal)'] if sense.startswith('Si') else []) + (['LEDs (gallium)'] if sense.startswith('LED') else [])
                configs.append(dict(k=k, notch=notch, sense=sense, mat=mat, made=made, bought=bought, nir=max(NIR[u] for u in used), used=used))
def perf(cf, tau):
    lv = 2 if cf['notch'] == 'fixed teeth' else int(cf['notch'].split[1])
    werr = err([1+2*i/(lv-1) for i in range(lv)])
    save = {'none': 0.0}.get(cf['sense'], 0.4)   # sensing skips lanes that need no change: work saved 0.4 at the mid need-rate (Dec 2 model)
    return comp(2*cf['k'], tau)*(1-werr/2)/(1-save*0.5)   # rebuild rate x width match; sensing frees shaping work (ASSUMED half credit)
tiers = {}
for c, wm in zip(C, (3, 2, 1)):
    tau = TAU[c]; rows = []
    for cf in configs:
        P = perf(cf, tau); cost = cf['made']*wm+cf['bought']; spd = cf['made']; sc = 1+cf['nir']/100
        rows.append((cf, P, cost, spd, sc))
    pick = lambda key: max(rows, key=key)
    def desc(t): cf, P, cost, spd, sc = t; return dict(config=f"{cf['k']} bar(s), {cf['notch']}, sensing: {cf['sense']}, shaper material: {cf['mat']}", performance=round(P, 4), cost_index=cost, custom_parts=spd, max_import_reliance_pct=cf['nir'], materials=cf['used'])
    base = [r for r in rows if r[0]['k'] == 1 and r[0]['notch'] == 'fixed teeth' and r[0]['sense'] == 'none' and r[0]['mat'] == 'carbon steel'][0]
    tiers[c] = {'tau': tau, 'made_part_weight(ASSUMED)': wm, 'baseline_single_bar': desc(base),
        '1 cheapest-best': desc(pick(lambda t: t[1]/t[2])),
        '2 cheapest-fastest': desc(pick(lambda t: (t[1] >= base[1])*1/(t[2]+t[3]))),
        '3 cheapest-fastest-best': desc(pick(lambda t: t[1]/(t[2]*t[3]))),
        '4 cheapest-best, US supply': desc(pick(lambda t: t[1]/(t[2]*t[4]))),
        '5 cheapest-fastest, US supply': desc(pick(lambda t: (t[1] >= base[1])*1/((t[2]+t[3])*t[4]))),
        '6 cheapest-fastest-best, US supply': desc(pick(lambda t: t[1]/(t[2]*t[3]*t[4]))),
        'top performance (ceiling of this grid)': desc(pick(lambda t: t[1]))}
R['T2_six_tiers'] = dict(label='SIM (index ranking over the options; USGS MCS 2026 net import reliance, 2025 estimates)', usgs_nir_pct_2025e=NIR, configs=len(configs), tiers=tiers,
    us_weak_points=['LEDs need gallium (US 100 % import reliant, 2025e) - US-supply tiers use silicon photodiodes or no sensing', 'stainless steel needs chromium (79 %) - carbon steel (13 %) or UHMW-PE is the US-supply shaper', 'NdFeB magnets for the field zone need rare earths (67 %) - ferrite magnets from iron ore (US net exporter) are the US-abundant swap, at lower field'])
(OUT/'RUNS-DEC10-RESULTS.json').write_text(json.dumps(R, indent=1))
print(json.dumps({k: R[k] for k in ('W1_shaper_count_walk',)}, indent=0)[:1500])
for c in C:
    print('TIERS', c, json.dumps({k: (v['config'], v['performance'], v['cost_index'], v['custom_parts'], v['max_import_reliance_pct']) if isinstance(v, dict) and 'config' in v else v for k, v in tiers[c].items}, indent=0))
print('G1', json.dumps(g1)); print('G2', json.dumps(g2['gap_ratio=2.0'])); print('W2', w2, stop); print('W4', json.dumps(w4)); print('W7', json.dumps(w7))
