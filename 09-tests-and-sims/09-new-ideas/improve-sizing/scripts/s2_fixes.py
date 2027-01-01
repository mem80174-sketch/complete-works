#!/usr/bin/env python3
""" improvement-sizing pass on the 42 ROOM TO IMPROVE rows (maxed-audit-).
Every 'before' figure is re-run from STEP4-SIM-LIBRARY/simlib.py (same function the audit flagged).
Every 'after' figure is computed here from the same model with ONE lever changed, the lever taken from the items/words
(source tags in each record). Public reference values are cited inline. ASSUMED inputs are labelled ASSUMED.
All results are SIM ONLY (first-order) and still need real-world tests. No over-unity. Never put these figures in claims."""
import sys, json, math, io, contextlib
import numpy as np
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
OUT = '/workspace/legal/09-new-ideas/improve-sizing-/outputs/'
def q(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO): return f(*a, **k)
def pct(a, b):
    try: return round(100.0 * (b - a) / abs(a), 1)
    except ZeroDivisionError: return None
R = {}
def rec(key, rows, **kw): kw['rows'] = rows; R[key] = kw

# ---------------- G1 #1 vehicle: range per kg vs diesel ----------------
r = q(S.noil_powertrain_compare_344)['rows']
na = r['sodium-ion pack + electric motor (PICK186)']['x_of_diesel_per_kg_wmb']
lis = r['Li-S buffer + motor (#83/#69/#269, early tech)']['x_of_diesel_per_kg_wmb']
ef = r['e-diesel / e-kerosene in the same engine (the plant, PICK183)']['x_of_diesel_per_kg_wmb']
sofc = r['e-fuel in SOFC-GT hybrid (#319/#73)']['x_of_diesel_per_kg_wmb']
hyb = [round(0.5 * a + 0.5 * b, 3) for a, b in zip(na, ef)]   # 50/50 energy-store mass split (ASSUMED split, mode)
rec('G1', [1], name='Self-propelled service / care vehicle (Starhitch / Lifehaven)',
    metric='usable energy per kg carried, as a share of diesel (1.0 = same range per kg as diesel)',
    before=dict(worst=na[0], mid=na[1], best=na[2], src='noil_powertrain_compare_344, sodium-ion row'),
    modes=[dict(tier='C', name="Li-S pack (the #269 'batteries, every type', )", worst=lis[0], mid=lis[1], best=lis[2]),
           dict(tier='M', name="Hybrid: half battery, half e-fuel by mass (, : ''); 50/50 split ASSUMED", worst=hyb[0], mid=hyb[1], best=hyb[2]),
           dict(tier='P', name="E-fuel from the plant in the same drive (the #319 new-fuel sweep  + plant PICK183); SOFC-GT form (#319) shown as upper mode", worst=ef[0], mid=ef[1], best=ef[2], upper_mode=dict(worst=sofc[0], mid=sofc[1], best=sofc[2]))],
    best_key='P', after=dict(worst=ef[0], mid=ef[1], best=ef[2]),
    method='derived from public energy densities already in the library (EIA/DOE LHVs; maker/review figures); no new inputs except the 50/50 hybrid split (ASSUMED)',
    physics_bound='Batteries alone: YES (energy per kg is chemistry-bound, ~1/12-1/40 of diesel). With the e-fuel mode: range per kg matches diesel; SOFC-GT up to ~1.6x but bulky stack.',
    new_matter="Likely NO for the e-fuel/hybrid modes as such (e-fuel in PN-8BC/PN-8E1/E2; Li-S, sodium-ion in PPA-17); YES for tying them to the PPA-1 vehicle (PPA-1 filed Nov 23, before  words)",
    cost_note='e-fuel costs ~2.1x fossil diesel at mid (efuel_his_plant_341: $1.54/L vs ~$0.75/L)')

# ---------------- G2 prism routing field of view (#7 #81 #82 #97) ----------------
pr = q(S.prism_route_74)
T0 = [pr['worst'], pr['mid'], pr['best']]
rc = (0.01, 0.005, 0.002)           # the coated surfaces (#81), same as library
L_m, D_m = 0.30, 0.04               # ASSUMED A-pillar-scale periscope: 0.30 m long, 0.04 m clear aperture
fov0 = 2 * math.degrees(math.atan(D_m / (2 * L_m)))     # bare mirror tube acceptance (geometric)
def relay(Fnum):
    f = Fnum * D_m; n_stage = max(1, math.ceil(L_m / (4 * f)))
    fov = 2 * math.degrees(math.atan(1 / (2 * Fnum)))      # field set by lens f-number, not tube length
    T = [t * (1 - r_) ** (4 * n_stage) for t, r_ in zip(T0, rc)]  # 2 lenses x 2 coated faces per relay stage
    return fov, n_stage, [round(x, 3) for x in T]
fovM, nM, TM = relay(2.0); fovP1, nP, TP = fovM, nM, TM   # P keeps f/2 lenses (f/1 relays are aberration-heavy)
k_ch = 3; fovP = k_ch * fovP1        # the #82 multiple prisms + #285 compound array: 3 side-by-side channels, each its own field
rec('G2', [7, 81, 82, 97], name='Prism / periscope light routing (optical stack #7, coatings #81/#97, multiple prisms #82)',
    metric='full field of view passed around the blind spot (degrees), with light passed (share)',
    before=dict(field_deg=round(fov0, 1), light=dict(worst=T0[0], mid=T0[1], best=T0[2]), src='prism_route_74 + geometric acceptance of a mirror tube (L 0.30 m, D 0.04 m ASSUMED)'),
    modes=[dict(tier='C', name='Mirror tube with the per-surface coatings only (#81,  )', field_deg=round(fov0, 1), light=T0),
           dict(tier='M', name="Add the lens stack / magnifying glass as relay lenses, f/2 ('', #57  ; 'Include magnify glass n concepts',  )", field_deg=round(fovM, 1), relay_stages=nM, light=TM),
           dict(tier='P', name="f/2 lens stack + the multiple prisms side by side as a compound array (#82 'checking multiple prisms in anything', ; #285 compound arrays 'wide view, no moving parts', ), 3 channels", field_deg=round(fovP, 1), relay_stages=nP, light=TP)],
    best_key='P', after=dict(field_deg=round(fovP, 1), light=dict(worst=TP[0], mid=TP[1], best=TP[2])),
    gain=dict(field_x=round(fovP / fov0, 1), field_abs_deg=round(fovP - fov0, 1), light_mid_pts=round(100 * (TP[1] - T0[1]), 1)),
    method='first-order geometric optics: field from lens f-number (atan 1/2F); relay count = L/(4f); coated-surface loss as in the library; seams between the 3 channels not modelled (needs ray-trace + bench)',
    physics_bound='Partly: brightness (etendue) rule means field x aperture cannot grow for free; each relay costs ~2-4% light; wide field needs more channels (seams).',
    new_matter='Mostly NO: lens stacks (#57), magnifying glass, multiple prisms, reflective coatings and compound arrays are each in filed text (PN-8A, PN-8D, PPA-17). The combination on the blind-spot route and the sized field figures are new detail.')

# ---------------- G3 two-store pack (#8 #26 #86 #106) ----------------
sc = q(S.storage_compare_341)['by_store']; ob = q(S.oil_baseline_341)
def two_store(flex=0.0, heat_capture=(0.0, 0.2, 0.4), day_h=12, lull_h=72, lulls=(6, 4, 2), crf=0.102, heat_value=(0.07, 0.09, 0.11)):
    out = []
    for i in range(3):
        lfp = sc['LFP_daily']['capex_usd_kWh_wmb'][i]; nai = sc['NaIon_daily']['capex_usd_kWh_wmb'][i]; fe = sc['IronAir_multiday']['capex_usd_kWh_wmb'][i]
        dw = ob['mid' if i == 1 else ('worst' if i == 2 else 'best')]
        lh = lull_h * (1 - flex)
        b = day_h * lfp * crf + 600 * crf + lulls[i] * lh * dw
        rte = (0.33, 0.38, 0.45)[i]; hc = lulls[i] * lh * (1 / rte - 1) * heat_capture[i] * heat_value[i] / 0.85
        c = day_h * nai * crf + lh * fe * crf - hc
        out.append(round(c / b, 3))
    return out
base = two_store; assert abs(base[1] - 1.193) < 0.002, base
flex_tab = {f: two_store(flex=f) for f in (0.1, 0.2, 0.3, 0.4, 0.5)}
heat_max = two_store(heat_capture=(0.4, 0.6, 0.8))
both = two_store(flex=0.3, heat_capture=(0.4, 0.6, 0.8))
def breakeven(i):
    for f in np.arange(0, 0.951, 0.01):
        if two_store(flex=f)[i] <= 1.0: return round(float(f), 2)
    return None
be = [breakeven(i) for i in range(3)]
rec('G3', [8, 26, 86, 106], name='Two-store power pack funded by the stores / heat loop (#8 split paths row, #26 cross-feed, #86 stores, #106 heat harvest)',
    metric='two-store pack cost / (LFP + diesel backup) cost per kW-year of firm power (1.0 = equal; below 1 = cheaper)',
    before=dict(worst=base[0], mid=base[1], best=base[2], src='two_store_pack_341'),
    modes=[dict(tier='C', name="More of the heat recapture into the heat store (#106 '',  ; #26 'one feeds heat one power', ): capture 40/60/80% ASSUMED (<= loss heat)", worst=heat_max[0], mid=heat_max[1], best=heat_max[2]),
           dict(tier='M', name="Syldrun flex: the control layer shifts 30% of the lull load in time (Syldrun routing per hour, HSYLCTL1; 'Syldrun flex across all the plants'); applied to BOTH packs for a fair test; 30% ASSUMED", worst=flex_tab[0.3][0], mid=flex_tab[0.3][1], best=flex_tab[0.3][2]),
           dict(tier='P', name='Both together (flex 30% + heat 40/60/80%)', worst=both[0], mid=both[1], best=both[2])],
    flex_sweep={str(k): v for k, v in flex_tab.items}, breakeven_flex_share=dict(worst=be[0], mid=be[1], best=be[2]),
    best_key='P', after=dict(worst=both[0], mid=both[1], best=both[2]),
    method='same cost model as two_store_pack_341 (public capex bands); only the lull energy (flex share) and heat-capture share changed; flex share and capture are ASSUMED (no measured load data)',
    physics_bound='No, it is a cost gap. Heat credit is small by physics (low-grade heat); the real lever is how much of the multi-day lull load can wait.',
    new_matter='NO for the levers (Syldrun routing, stores, heat store are filed); the break-even flex share is a new number only.')

# ---------------- G4 #10 latch pulse ----------------
lp = q(S.latch_pulse_tower_t3247u)
lp2 = q(S.latch_pulse_tower_t3247u, burst_bits=(1, 16, 64, 256, 1024))
b0 = [lp['worst'], lp['mid'], lp['best']]
b1 = [max(v for k, v in rw.items if k.startswith('burst')) for rw in lp2['rows']]
cap = [round(100 * (1 - c), 1) for c in (0.5, 0.2, 0.05)]
rec('G4', [10], name='Pulsed / change-only light source with the latch',
    metric='% laser energy saved vs always-on (best burst size)',
    before=dict(worst=b0[0], mid=b0[1], best=b0[2], src='latch_pulse_tower_ (bursts up to 64 bits)'),
    modes=[dict(tier='C', name='Bursts of 64 (current)', worst=b0[0], mid=b0[1], best=b0[2]),
           dict(tier='M', name="Longer latch-held bursts, 256 bits (the 'pulsed the laser ... ', )", worst=lp2['rows'][0]['burst256'], mid=lp2['rows'][1]['burst256'], best=lp2['rows'][2]['burst256']),
           dict(tier='P', name='Bursts of 1,024 bits (holding delay ~102 ns at 10 Gb/s)', worst=b1[0], mid=b1[1], best=b1[2])],
    best_key='P', after=dict(worst=b1[0], mid=b1[1], best=b1[2]), ceiling=dict(worst=cap[0], mid=cap[1], best=cap[2]),
    method='library formula, burst size extended; turn-on 1 ns (public), 10 Gb/s slot ASSUMED',
    physics_bound='YES, nearly: saving can never exceed the share of bits that do not change (50/80/95%). 1,024-bit bursts reach 49.0/79.8/95.0 of that.',
    new_matter='NO (burst grouping by the latch is in the filed text); new detail is only the burst-size sweep and its delay cost.')

# ---------------- G5 #64 (mapped sim = GPGP cleanup fleet) ----------------
gp = q(S.gpgp_fleet_92)
gp3 = q(S.gpgp_fleet_92, units=(90, 300, 900))
rec('G5', [64], name='C2 pocket-trigger storing mode (flag came from the ocean-cleanup fleet sim)',
    metric='years to clear the Pacific garbage patch macro mass',
    before=dict(worst=gp['worst'], mid=gp['mid'], best=gp['best'], src='gpgp_fleet_92'),
    modes=[dict(tier='C', name='Current fleet (30/100/300 rafts)', worst=gp['worst'], mid=gp['mid'], best=gp['best']),
           dict(tier='M', name="3x the rafts built by the self-building factory (#301, ; the goal  : 'Can clean the great pacific garbage dump')", worst=gp3['worst'], mid=gp3['mid'], best=gp3['best'])],
    best_key='M', after=dict(worst=gp3['worst'], mid=gp3['mid'], best=gp3['best']),
    method='library model; years scale 1/fleet size; catch rate per raft unchanged (the big unknown, needs a sea trial)',
    physics_bound='No, but it is a scale/cost lever, not a better design: 3x rafts = 3x cost. The real unknown is catch per raft in dilute water.',
    mismatch='YES: the flagged sim is the cleanup fleet ("#305/#64" in the sim tag); row #64 itself is the pocket-trigger storing mode, which this sim does not test. Re-tag #64 as WAITING ON REAL TESTING.',
    new_matter='NO (cleanup fleet and self-building factory are filed in PN-8E1 / PN-8A family).')

# ---------------- G6 #79 space watering ----------------
sw = q(S.space_watering_92)
rec('G6', [79], name='Ocean-wave concepts (flag came from the space-watering check)',
    metric='energy per tonne of water delivered: lift to orbit vs desalinate on Earth (ratio)',
    before=dict(value=sw['leo_vs_desal_energy_ratio'], note='space watering needs ~2,657x more energy per tonne than desalting', src='space_watering_92'),
    modes=[dict(tier='P', name="Drop the space-water mode; use the wave/island plant on Earth (#79 'Add ocean waves concepts',  ; island desal / e-fuel)", value='~2,657x less energy per tonne than any space-water route')],
    best_key='P', after=dict(value=1.0, note='Earth desalting = 1x (baseline)'),
    method='library energy figures: LEO ideal 9.3 kWh/kg vs desal 3-4 kWh/m3',
    physics_bound='YES for space watering (orbital energy). Nothing to improve there; the Earth-side route already wins.',
    new_matter='NO (desalination with the plants is in PN-8A / PN-8BC / PN-8E filed text).')

# ---------------- G7 adaptive skin (#111 #112 #113) ----------------
ask = q(S.adaptive_skin_74)
L_bg = (10000, 3000, 300); panel = (1500, 3000, 5000)
rho = 0.90  # diffuse white reflectance, ASSUMED (typical white coatings 0.85-0.95)
E_shade, E_sun = 10000, 100000   # lux: daylight not direct sun ~10,000-25,000; direct sun ~32,000-100,000 (Wikipedia 'Lux' table)
def lum(E): return rho * E / math.pi   # Lambertian: L = rho E / pi (cd/m2 = nits)
m_shade = [round(min((lum(E_shade) + p) / b, 1.0), 2) for p, b in zip(panel, L_bg)]
m_sun = [round(min((lum(E_sun) + p) / b, 1.0), 2) for p, b in zip(panel, L_bg)]
vs = ask['view_share']; Nv = 9
vsN = [round(min(v * Nv, 1.0), 3) for v in vs]
rec('G7', [111, 112, 113], name='Camera + pixel skins that match the background (cameras #111, pixels+prisms #112, spread/combined pixels #113)',
    metric='brightness match to a bright sky (1 = matches) and share of viewing directions served',
    before=dict(match=dict(worst=ask['worst'], mid=ask['mid'], best=ask['best']), view_share=dict(worst=vs[0], mid=vs[1], best=vs[2]), src='adaptive_skin_74'),
    modes=[dict(tier='C', name="Reflective under-layer that adds reflected daylight to the panel (the #97 'reflective '; #81 coatings), side in shade (10,000 lux)", match=m_shade),
           dict(tier='M', name='Same, sunlit side (100,000 lux)', match=m_sun),
           dict(tier='P', name="The prisms over the pixels sending 9 different views (#112 'pixels anywhere ... using the prism tech',  ; #113 spreading / combining pixels, ) - each view gets 1/9 of the pixels", view_share=vsN)],
    best_key='C+P', after=dict(match=dict(worst=m_shade[0], mid=m_shade[1], best=m_shade[2]), view_share=dict(worst=vsN[0], mid=vsN[1], best=vsN[2])),
    method='Lambertian reflection L = rho*E/pi (rho 0.90 ASSUMED; daylight illuminance from public tables); multi-view share = 9 x single view, resolution /9',
    physics_bound='Partly: a reflector cannot copy the sky colour/pattern by itself (panel still needed); multi-view trades resolution 1:1 for view count.',
    new_matter='NO for the parts (reflective coatings, pixels + prisms filed in PN-8A/PN-8D); the sized match and view figures are new detail.')

# ---------------- G8 #126 optical store density ----------------
dram = 500.0   # bits/um2, library figure
lam = 0.405
per_layer = 1 / lam ** 2
need_layers_1 = math.ceil(dram / per_layer)
combos = {}
for colors in (1, 2, 4):
    for bits in (1, 2):
        combos[f'{colors}col_{bits}bit'] = math.ceil(dram / (per_layer * colors * bits))
rec('G8', [126], name='Card 2 store redesign: store works like the prism memory, using light, pixels and colours',
    metric='layers needed to match DRAM density (~500 bits/um2) at 405 nm',
    before=dict(value=need_layers_1, note='1 bit per lambda^2 per layer, single colour', src='optical_store_density'),
    modes=[dict(tier='C', name="2 colours per spot (the #126 'using light and pixels only, and colors')", value=combos['2col_1bit']),
           dict(tier='M', name='4 colours per spot', value=combos['4col_1bit']),
           dict(tier='P', name='4 colours x 2 brightness levels per colour (the #112 pixels modified via colours; levels ASSUMED readable)', value=combos['4col_2bit'])],
    best_key='P', after=dict(value=combos['4col_2bit']),
    gain=dict(layers_fewer=need_layers_1 - combos['4col_2bit'], pct=pct(need_layers_1, combos['4col_2bit'])),
    method="same density rule as the library; colours and levels multiply bits per spot (ASSUMED separable; crosstalk not modelled). Public anchor: a 100-layer optical disk has been shown (Zhao et al., Nature 626, 772, 2024)",
    physics_bound='Partly: spot size is diffraction-bound (~lambda); gains come only from layers x colours x levels, each with crosstalk cost.',
    new_matter='NO for colours/pixels (in #126/#112 filed text, PN-8A); the layer-count sizing is new detail.')

# ---------------- G9 #148 ----------------
obs = q(S.obstacle_78)
rec('G9', [148], name='Path throttle-check: split into smaller faster forms, then rejoin',
    metric='flagged sim: step height / gap a split-and-rejoin spider can cross',
    before=dict(value=f"PASS: legs {obs['mid']} m step mid; joined sections bridge 4-8 m", src='obstacle_78'),
    modes=[], best_key=None, after=None,
    method='no sim fix possible: the only open point is the frame strength of joined sections, which needs a structural model with real dimensions and a physical test',
    physics_bound='n/a (the sim already passes)',
    mismatch='Flag came from the "needs_sim / physical test" note, not a shortfall. Re-tag #148 as WAITING ON REAL TESTING.',
    new_matter='n/a')

# ---------------- G10 #172 ----------------
mg = q(S.magnetic_90)
rec('G10', [172], name='Magnetic charge-pull / road-tilt sliding of path carriers',
    metric='flagged sim: magnetic push on storm air',
    before=dict(value=mg['mid'], note='magnetic force / pressure force on neutral storm air at 1 T (FAIL)', src='magnetic_90'),
    modes=[], best_key=None, after=None,
    method='no fix: the FAIL is about storm air, which barely conducts. Row #172 moves path carriers, which this sim does not test.',
    physics_bound='YES for storm air (physics). Not applicable to #172.',
    mismatch='YES: the sim tag lists #172 among magnet rows; its FAIL is the storm use. Re-tag #172 as WAITING ON REAL TESTING.',
    new_matter='n/a')

# ---------------- G11 #200 wide core ----------------
def modes_(core_um, NA, lam_um): V = 2 * math.pi * (core_um / 2) * NA / lam_um; return V, max(1.0, V * V / 2)
Vw, Mw = modes_(200, 0.22, 0.85); Vn, Mn = modes_(50, 0.20, 0.85); Vs, Ms = modes_(9, 0.12, 1.31)
rec('G11', [200], name='Larger endpoints let more in: wider cable that narrows less',
    metric='share of light from a wide end that can pass into a narrower core (incoherent light, brightness rule)',
    before=dict(value='step-index wide core ~20 MHz km; single-mode >100 GHz km', src='wide_core_bw'),
    modes=[dict(tier='C', name='200 um wide end -> 50 um core (the "narrows less")', value=round(min(1, Mn / Mw), 3)),
           dict(tier='M', name='200 um wide end -> single-mode 9 um core', value=round(min(1, Ms / Mw), 6)),
           dict(tier='P', name='No narrowing at all (the "narrows less" taken to the limit): passes 100%, but bandwidth-distance stays at the wide-core level', value=1.0)],
    best_key='P', after=dict(value='100% pass only if the cable never narrows; then bandwidth stays at the wide-core level'),
    method=f'mode counts M ~ V^2/2 (V = 2 pi a NA / lambda): wide {round(Mw)} modes, 50 um {round(Mn)}, single-mode 1; max pass = M_narrow / M_wide',
    physics_bound='YES (brightness / etendue rule): wide-in and narrow-fast cannot both be had in one passive cable. the honesty note already says the narrowest section sets throughput.',
    new_matter='NO.')

# ---------------- G12 #201 fiber floor ----------------
spans = {k: round(20 / v) for k, v in (('standard', 0.20), ('ultra-low-loss glass', 0.14), ('hollow-core record', 0.091))}
rec('G12', [201], name='Fiber using the prism / angle-bounce ideas along the cable',
    metric='fiber loss, dB per km (lower is better); km per 20 dB loss budget',
    before=dict(value=0.14, span_km=spans['ultra-low-loss glass'], src='fiber_floor (glass near its Rayleigh floor)'),
    modes=[dict(tier='P', name="Guide light in air by angle-bounce off thin glass walls (the #201 'prism, diffraction, and angle-bounce ideas ... along the cable', ). Public record: 0.091 dB/km hollow-core (Petrovich et al., Nature Photonics 2025, doi 10.1038/s41566-025-01747-5)", value=0.091, span_km=spans['hollow-core record'])],
    best_key='P', after=dict(value=0.091, span_km=spans['hollow-core record']),
    gain=dict(abs=round(0.091 - 0.14, 3), pct=pct(0.14, 0.091), span_pct=pct(spans['ultra-low-loss glass'], spans['hollow-core record'])),
    method='published measured value (not a sim); also ~45% lower delay (same paper)',
    physics_bound='YES for solid glass (Rayleigh floor). The gain exists only in the hollow-core route, which is PUBLIC prior art.',
    new_matter='NO in a useful sense: hollow-core fiber is public (Southampton / Microsoft). Hollow-core is also already named in PPA-17, PPA-20A/B and PN-8BC.')

# ---------------- G13 #212 analog front end ----------------
def enob(jit_fs, f=10e9): return (-20 * math.log10(2 * math.pi * f * jit_fs * 1e-15) - 1.76) / 6.02
e100, e10 = enob(100), enob(10)
rec('G13', [212], name='Replacing / removing the analog front end of an ADC or DAC',
    metric='effective bits at 10 GHz, limited by sampling timing jitter',
    before=dict(value=round(e100, 1), note='electronic sampling ~100 fs jitter; and the wording fails as written (input is analog until sampled)', src='MANUAL row note + jitter formula'),
    modes=[dict(tier='C', name="Reword to 'minimal analog' (the #222, : 'using less analog might be possible and should make things better')", value='wording fix (no number)'),
           dict(tier='P', name="Plus the prism / optics converter as the sampler (#216, ) at ~10 fs optical-sampling jitter", value=round(e10, 1))],
    best_key='P', after=dict(value=round(e10, 1)), gain=dict(abs=round(e10 - e100, 1), pct=pct(e100, e10)),
    method='standard jitter limit ENOB = (-20 log10(2 pi f sigma) - 1.76)/6.02; 10 fs / 100 fs are the library figures',
    physics_bound='YES: some analog boundary always stays (the world is analog); only how little analog is left can change.',
    new_matter="NO: 'minimal analog' (#222) and the optics converter (#216) are the filed rows; it is a wording change at conversion.")

# ---------------- G14 capsule marks overhead (#224 #253 #254 #259) ----------------
om = q(S.overhead_marks)
def ovh(mark, payload): return round(100 * mark / (mark + payload), 2)
cap4k = [ovh(m, 4096) for m in (64, 16, 4)]
mix = 0.8 * 4 + 0.2 * 64      # distance-adaptive: 80% short hops use 4-bit marks, 20% long use 64 (mix ASSUMED)
adapt = [ovh(mix, 512), ovh(0.8 * 4 + 0.2 * 16, 512), ovh(4, 512)]
both14 = [ovh(mix, 4096), ovh(0.8 * 4 + 0.2 * 16, 4096), ovh(4, 4096)]
rec('G14', [224, 253, 254, 259], name='Capsule marks / dots / fade layers (pill capsule #224, bits-per-step #253, inbound marking #254, no-fade fuel capsules #259)',
    metric='% of the link spent on capsule marks',
    before=dict(worst=om['worst'], mid=om['mid'], best=om['best'], src='overhead_marks (512-bit payload)'),
    modes=[dict(tier='C', name="Marks sized by distance: short hops get thin marks (the #224 ' is going',  ); 80/20 short/long mix ASSUMED", worst=adapt[0], mid=adapt[1], best=adapt[2]),
           dict(tier='M', name="One capsule around a bigger group of bits, 4,096 bits (the #224 'a capsule ... protecting tiny bits inside')", worst=cap4k[0], mid=cap4k[1], best=cap4k[2]),
           dict(tier='P', name='Both together', worst=both14[0], mid=both14[1], best=both14[2])],
    best_key='P', after=dict(worst=both14[0], mid=both14[1], best=both14[2]),
    method='framing arithmetic (mark / (mark + payload)); payload 4,096 bits and the 80/20 mix are ASSUMED; bigger capsules add holding delay and more to resend on an error',
    physics_bound='No, it is arithmetic; the trade-off is delay and resend size.',
    new_matter='NO (capsule wrapping and distance-timed fades are in filed text); only the sizing is new.')

# ---------------- G15 #225 diode lining ----------------
def s21_shunt(C_pF, f_GHz, Z0=50.0):
    x = 2 * math.pi * f_GHz * 1e9 * C_pF * 1e-12 * Z0; return 20 * math.log10(2 / math.sqrt(4 + x * x))
loss_db = {f: round(s21_shunt(0.13, f), 3) for f in (1, 10, 30)}
v_lost_pct = {f: round(100 * (1 - 10 ** (loss_db[f] / 20)), 1) for f in loss_db}
dl = q(S.diode_line)
rec('G15', [225], name='C-shape lined with diodes',
    metric='% of a 1 V signal lost per diode',
    before=dict(worst=dl['worst'], mid=dl['mid'], best=dl['best'], src='diode_line (diode in the main path)'),
    modes=[dict(tier='P', name="Diodes as a lining along the sides of the C-shape, not across the path (the #225 '.', ); one 0.13 pF guard diode (TI TPD1E0B04 datasheet: 0.13 pF typ, 10 nA max leakage)", pct_lost_at_GHz=v_lost_pct, dB=loss_db)],
    best_key='P', after=dict(worst=v_lost_pct[30], mid=v_lost_pct[10], best=v_lost_pct[1]),
    method='shunt-capacitor insertion loss on a 50-ohm line, |S21| = 2/sqrt(4+(wCZ0)^2); DC loss ~0 (10 nA leakage)',
    physics_bound='No for guards; a diode IN the path always drops ~0.1-0.7 V (physics).',
    new_matter="NO: the 'lined with diodes' words are filed (PPA-FS-A, PN-8D); the electrical hookup choice is an implementation option (sealed file).")

# ---------------- G16 #226 tiny switches ----------------
rec('G16', [226], name='Tiny switches like house wall switches',
    metric='switch time vs CMOS logic (~10 ps)',
    before=dict(value='1 us / 100 ns / 10 ns (1,000-100,000x slower)', src='nems_switch'),
    modes=[], best_key=None, after=None,
    method='no fix: switch speed of a moving part is mechanics-bound. the words (turn a light on and off) are power on/off use, which the sim already passes (zero leakage when off).',
    physics_bound='YES for logic speed. The on/off (power gating) use already passes.',
    mismatch='The shortfall is about using it as logic, which the owner did not ask for. Re-tag #226 as AT LIMIT.',
    new_matter='n/a')

# ---------------- G17 exhaust heat lane (#260 #330 #331 #348) ----------------
def carnot(th, tc): return 1 - (tc + 273.15) / (th + 273.15)
def te(th, zt, tc): m = math.sqrt(1 + zt); return carnot(th, tc) * (m - 1) / (m + (tc + 273.15) / (th + 273.15))
TH = (250.0, 400.0, 600.0); ZT = (0.5, 1.0, 1.5); FIX = (50.0, 20.0, 5.0); Q = 40000.0   # 40 kW heat load, as in the full-run figure (ASSUMED)
base17 = [round(100 * (te(t, z, 25) * Q - f) / Q, 3) for t, z, f in zip(TH, ZT, FIX)]
assert abs(base17[1] - 12.375) < 0.01, base17
# cascade: TE cold side held at 80 C, rejected heat used as heat (the #106 'cooking', #26 'one feeds heat one power'); u = share of rejected heat actually used ASSUMED 50/70/85%
U = (0.5, 0.7, 0.85); TC2 = 80.0
el2 = [te(t, z, TC2) for t, z in zip(TH, ZT)]
use2 = [round(100 * (e + u * (1 - e)) - 100 * f / Q, 1) for e, u, f in zip(el2, U, FIX)]
ex2 = [round(100 * (e + u * (1 - e) * carnot(TC2, 25)) - 100 * f / Q, 2) for e, u, f in zip(el2, U, FIX)]
zt2 = [round(100 * (te(t, z, 25) * Q - f) / Q, 2) for t, z, f in zip(TH, (1.0, 1.5, 2.0), FIX)]
rec('G17', [260, 330, 331, 348], name='Exhaust-heat recovery lane on large engine/exhaust items (store-feed #260, List-B bonds #330, cleanup to biodiesel #331, grid backup #348)',
    metric='share of exhaust heat put back to use (electric only, then electric + heat)',
    before=dict(worst=base17[0], mid=base17[1], best=base17[2], src='#379 heat split cell model (sims_.py, net of fixed overhead on a 40 kW heat load)'),
    modes=[dict(tier='C', name='Better thermoelectric material, ZT 1.0/1.5/2.0 (public lab range; e.g. SnSe ZT ~2.6 at 923 K, Zhao et al., Nature 508, 373, 2014)', worst=zt2[0], mid=zt2[1], best=zt2[2], unit='% electric'),
           dict(tier='M', name="Cascade: keep the cell's cold side at 80 C and use the leftover heat as heat (the #106 '',  ; #26 'one feeds heat one power', ); heat-use share 50/70/85% ASSUMED", worst=use2[0], mid=use2[1], best=use2[2], unit='% of heat put to use (electric + heat)'),
           dict(tier='P', name='Same cascade counted fairly as work-equivalent (80 C heat is worth only ~16% of work)', worst=ex2[0], mid=ex2[1], best=ex2[2], unit='% work-equivalent')],
    best_key='M', after=dict(worst=use2[0], mid=use2[1], best=use2[2]), fair_after=dict(worst=ex2[0], mid=ex2[1], best=ex2[2]),
    method='TE efficiency formula and Carnot (same as the full-run #379 model); fixed overhead 50/20/5 W on a 40 kW heat load (ASSUMED, as in the full run); heat-use share ASSUMED',
    physics_bound='YES for electricity: Carnot ceiling 55.7% at mid and real cells reach only ~12-17%. The big jump is only in total heat USE (heat used as heat), not in electricity.',
    new_matter="YES for applying #379 (unfiled) to these rows; the heat-reuse cascade itself uses the filed #106/#26 words. Goes with #379, which is already on counsel's list.")

# ---------------- G18 #269 batteries -> aircraft range ----------------
er = q(S.electric_range_74)['range_km']
LD = (12, 15, 18); frac = (0.30, 0.35, 0.40)
lis_pack = (0.27, 0.36, 0.46)   # usable kWh/kg Li-S from noil_powertrain_compare_344 (public review ranges)
lis_range = [round(e * 3.6e6 * eta * ld * f / S.g / 1000) for e, eta, ld, f in zip(lis_pack, (0.85, 0.88, 0.90), LD, frac)]
rec('G18', [269], name='Batteries, every type (flag came from battery-plane range)',
    metric='km range, light electric aircraft (first order, before reserves)',
    before=dict(worst=er['Li-ion NMC pack'][0], mid=er['Li-ion NMC pack'][1], best=er['Li-ion NMC pack'][2], src='electric_range_74 (Li-ion)'),
    modes=[dict(tier='C', name="Solid-state pack (the #269 'every type', )", worst=er['Solid-state (emerging)'][0], mid=er['Solid-state (emerging)'][1], best=er['Solid-state (emerging)'][2]),
           dict(tier='M', name='Li-S pack (the #269; Li-S buffer #83/#69)', worst=lis_range[0], mid=lis_range[1], best=lis_range[2]),
           dict(tier='P', name="Hydrogen + fuel cell, no flame (the #319 new-fuel sweep includes solid-state hydrogen, )", worst=er['H2 700 bar + fuel cell'][0], mid=er['H2 700 bar + fuel cell'][1], best=er['H2 700 bar + fuel cell'][2])],
    best_key='P', after=dict(worst=er['H2 700 bar + fuel cell'][0], mid=er['H2 700 bar + fuel cell'][1], best=er['H2 700 bar + fuel cell'][2]),
    method='same Breguet-type first-order model as the library; Li-S pack energy from the library powertrain table',
    physics_bound='YES for batteries (chemistry-bound energy per kg). Best battery (Li-S) ~1.5-1.9x Li-ion; the big gain needs a fuel.',
    new_matter='NO (battery types, Li-S, hydrogen in PPA-17 / PPA-19 / PN-8E filed text).')

# ---------------- G19 #274 see-through airframe ----------------
ta = q(S.transparent_airframe_74)['table']
rec('G19', [274], name='New structures from the pieces (flag came from the see-through airframe check)',
    metric='stiffness-matched panel mass vs aluminium (lower is lighter); toughness vs aluminium',
    before=dict(value=ta['Polycarbonate']['plate_mass_vs_Al(stiffness)'], toughness_vs_Al=round(ta['Polycarbonate']['K_IC'] / 26, 2), src='transparent_airframe_74 (whole clear airframe FAILS on toughness)'),
    modes=[], best_key=None, after=None,
    method='no the-sourced fix closes the toughness gap: every clear material in the table is 0.03-0.12x aluminium toughness; see-through PANELS already pass',
    physics_bound='YES for a whole see-through primary airframe today (fracture toughness of clear solids).',
    sealed_option=dict(name='CFRP frame with 30% clear polycarbonate panels (implementation option)', mass_vs_Al=round(0.3*ta['Polycarbonate']['plate_mass_vs_Al(stiffness)']+0.7*ta['CFRP quasi-iso']['plate_mass_vs_Al(stiffness)'],3)),
    new_matter='n/a; a frame-plus-clear-panel layout is in the sealed options file only.')

# ---------------- G20 #285 space retrieval ----------------
sr0 = q(S.space_retrieve_t3127u)
sr1 = q(S.space_retrieve_t3127u, isp_s=(1500, 1500, 3000))
sr2 = q(S.space_retrieve_t3127u, isp_s=(1500, 1500, 3000), max_units=40)
rec('G20', [285], name='Eye-like sensing (flag came from the space capture-and-return check)',
    metric='of 5 object classes retrievable at the worst case (1 km/s plane change)',
    before=dict(worst=sr0['worst'], mid=sr0['mid'], best=sr0['best'], src='space_retrieve_ (worst uses chemical Isp 300 s)'),
    modes=[], sealed_option=dict(name='higher-Isp electric push for the worst case (implementation option, sealed file)', worst=sr1['worst'], units=sr1['units_needed']),
    best_key=None, after=None,
    method='library Tsiolkovsky model; only Isp (worst) and swarm cap changed. Docking / grab success still not modelled. Electric thrust is slow (months for 1 km/s), so this fits planned clean-up, not short-warning cases.',
    physics_bound='YES for objects on crossing paths at km/s with short warning (cannot be caught).',
    mismatch='Partly: #285 (eye-like sensing) is tagged in this sim for the grab-and-sense step; the shortfall is the propulsion, not the sensing.',
    new_matter='n/a (no the-sourced fix; electric propulsion is public).')

# ---------------- G21 #301 e-fuel plant cost ----------------
efb = q(S.efuel_his_plant_341)
fx = q(S.flex_electrolysis_341); flex = (fx['worst'], fx['mid'], fx['best'])
eff = (0.38, 0.45, 0.52); capex = (1.2, 0.9, 0.6); bio = (80, 50, 30); pc = (0.06, 0.09, 0.12); fos = (0.65, 0.75, 0.85)
def his_cost(power): return [round((9.97 / e) * p * (1 - f) + c * (1 - pcc) + 2.7 * b / 1000, 3) for e, p, f, c, pcc, b in zip(eff, power, flex, capex, pc, bio)]
free = his_cost((0, 0, 0))
be21 = [round((fo - fr) / ((9.97 / e) * (1 - f)), 4) for fo, fr, e, f in zip(fos, free, eff, flex)]
rec('G21', [301], name='Self-building autonomous factory (flag came from the e-fuel plant cost)',
    metric='$ per litre e-diesel from the combo plant vs fossil diesel (~$0.75/L)',
    before=dict(worst=efb['worst'], mid=efb['mid'], best=efb['best'], src='efuel_his_plant_341'),
    modes=[dict(tier='C', name='Free power (the most any cheaper power source of the could do)', worst=free[0], mid=free[1], best=free[2])],
    best_key=None, after=dict(worst=free[0], mid=free[1], best=free[2]), breakeven_power_usd_kWh=dict(worst=be21[0], mid=be21[1], best=be21[2]),
    method='library cost model with power price set to zero; break-even power price solved for fossil parity',
    physics_bound='Cost-bound: even with free power the mid case is ~1.27x fossil, because plant cost and carbon source dominate. Only cheaper bought equipment (not a sim lever) closes it.',
    new_matter='n/a')

# ---------------- G22 #302 ask-first vs rise time ----------------
rv0 = q(S.rise_vs_warning)
rv1 = q(S.rise_vs_warning, rise_min=(5, 5, 5), decide_min=(5, 2, 0.5))
rv2 = q(S.rise_vs_warning, rise_min=(5, 5, 5), decide_min=(0.5, 0.5, 0.5))
rec('G22', [302], name='Learning security observer, ask-first + all-undoable (flag came from the tsunami barrier timing)',
    metric='share of near-field tsunamis where the barrier is up in time',
    before=dict(worst=rv0['worst'], mid=rv0['mid'], best=rv0['best'], src='rise_vs_warning (worst = 30 min rise)'),
    modes=[dict(tier='C', name="Fast inflate-style rise, 5 min, in every case (the #262 pocket hose 'inflate and deflate ... apply it to the rest',  )", worst=rv1['worst'], mid=rv1['mid'], best=rv1['best']),
           dict(tier='M', name="Plus automatic rise because the rise is undoable (the #302 'always asks before and or makes all undoable')", worst=rv2['worst'], mid=rv2['mid'], best=rv2['best'])],
    best_key='M', after=dict(worst=rv2['worst'], mid=rv2['mid'], best=rv2['best']),
    method='library Monte Carlo (20,000 near-field arrival times, lognormal around 20 min; same seed); only rise and decide times changed (5 min rise ASSUMED reachable)',
    physics_bound='Partly: the earliest near-field waves (a few minutes) are always missed. Note the "farther from shore" placement makes this worse for near-field waves (the wave reaches it sooner).',
    new_matter='NO (undoable/auto in PN-8E1; inflatable sections in PPA-16; tsunami device in PN-8D); sizing only.')

# ---------------- G23 #316 tsunami bore / multiple rows ----------------
bd = q(S.bore_dissipation)
def step_T(r): return 4 * r / (1 + r) ** 2     # long-wave energy flux transmitted at a depth step (Lamb 1932, Hydrodynamics s.176), r = c2/c1 = sqrt(h2/h1)
rows_tab = {}
for crest_frac in (0.5, 0.8, 0.9):      # sill crest height as a share of water depth (ASSUMED)
    rr = math.sqrt(1 - crest_frac); one = step_T(rr) ** 2
    rows_tab[f'crest_{int(crest_frac*100)}pct'] = {n: round(one ** n, 3) for n in (1, 2, 3, 5)}
rec('G23', [316], name='Tsunami stop / bounce-back + energy device',
    metric='share of tsunami energy that still gets past (lower is better)',
    before=dict(value=rows_tab['crest_80pct'][1], note='one submerged row (crest at 80% of depth) passes this share; library bore_dissipation adds that a wall/spray only loses 15-37% of a mid wave (does not stop it)', bore_loss=dict(worst=bd['worst'], mid=bd['mid'], best=bd['best']), src='bore_dissipation + long-wave step rule'),
    modes=[dict(tier='C', name="One submerged row, crest at 80% of depth (current single device)", value=rows_tab['crest_80pct'][1]),
           dict(tier='M', name="3 rows ( : '')", value=rows_tab['crest_80pct'][3]),
           dict(tier='P', name='5 rows, crest at 90% of depth', value=rows_tab['crest_90pct'][5])],
    rows_table=rows_tab, best_key='P', after=dict(value=rows_tab['crest_90pct'][5]),
    method='linear long-wave reflection at depth steps (Lamb); rows treated as independent (no resonance between rows, ASSUMED); no breaking; needs flume / CFD',
    physics_bound='Partly: energy is reflected (the bounce-back), not destroyed; reflected energy goes back out to sea. Harvesting it is limited by device size.',
    new_matter="NO: the 'multiple pillar or rows' words are in filed PN-8E1/PN-8E2; the row-count sizing is new detail.")

# ---------------- G24 #319 e-fuel competitiveness ----------------
sofc_x = sofc
eq = [round(c / x, 3) for c, x in zip((efb['worst'], efb['mid'], efb['best']), sofc_x)]
rec('G24', [319], name='New fuel + best fuel/power combos',
    metric='$ per diesel-equivalent litre of useful work (the e-fuel cost / how much further it goes)',
    before=dict(worst=efb['worst'], mid=efb['mid'], best=efb['best'], note='in an ordinary engine; fossil ~$0.65/0.75/0.85', src='efuel_his_plant_341 + imp_array_efuel_309 verdict'),
    modes=[dict(tier='P', name="Burn it in the SOFC-GT form (#319 'best fuel/power combos', ) - goes ~1.5-1.7x further per kg", worst=eq[0], mid=eq[1], best=eq[2])],
    best_key='P', after=dict(worst=eq[0], mid=eq[1], best=eq[2]),
    method='library cost and SOFC-GT range factor; stack cost and bulk not included (it would raise the cost)',
    physics_bound='No; cost gap shrinks from ~2.1x to ~1.3x fossil at mid, beats fossil only in the best case.',
    note_hold='The surplus-power part of this sim uses a held item (counsel first); not used here.',
    new_matter='NO (SOFC / e-fuel in PN-8E1/PN-8E2 filed text).')

# ---------------- G25 #324 carrier ----------------
cr = q(S.carrier_311)
rec('G25', [324], name='Giant spider carrier',
    metric='t payload',
    before=dict(worst=cr['worst'], mid=cr['mid'], best=cr['best'], src='carrier_311 (before)'),
    modes=[dict(tier='P', name="the short-hop mode () already in the row: rotor + lift-jet combo on 100 km hops", value='112.8 t mid (row record; not re-run here)')],
    best_key=None, after=None,
    method='no new lever: payload is set by rotor disk loading and engine power (momentum theory); the airship and short-hop modes are already logged and filed',
    physics_bound='YES (rotor lift ceiling).', new_matter='NO.')

# ---------------- G26 #378 memory stick ----------------
tower_W, tower_TBs = 128.0, 4.61            # Gen-1 two towers: 4.61 TB/s at 128 W in the towers (sim, PRODUCT-LADDER s19)
pJb = tower_W / (tower_TBs * 1e12 * 8) * 1e12
links = {'A_DDR5_DIMM': (44.8, 5.9), 'B_E3S': (31.5, 25.0), 'B_AIC_x16': (63.0, 75.0)}
cut = {}
for k, (GBs, slotW) in links.items:
    P = GBs * 1e9 * 8 * pJb * 1e-12
    cut[k] = dict(tower_W=round(P, 2), slot_W=slotW, cut_needed=round(P / slotW, 2))
rec('G26', [378], name='Plug-in memory stick (lowest C-tier buyer option)',
    metric='x power cut still needed to fit the slot (1.0 = fits; below 1 = room left)',
    before=dict(A=17.0, B_E3S=4.0, B_card=1.3, src='sims_.py Q55 (whole package parts 143 W mid, with Syldrun duty 0.7)'),
    modes=[dict(tier='P', name="Right-size the towers to the stick's own link speed - 'smaller stacks and or less' (the : '?')", by_slot=cut)],
    best_key='P', after=dict(A=cut['A_DDR5_DIMM']['cut_needed'], B_E3S=cut['B_E3S']['cut_needed'], B_card=cut['B_AIC_x16']['cut_needed']),
    method=f'derived: tower energy per bit {round(pJb,2)} pJ/bit (128 W / 4.61 TB/s, sim) x the slot link ceiling (DDR5-5600 44.8 GB/s; PCIe 5 x8 31.5, x16 63 GB/s, public). Assumes tower power scales with bandwidth (ASSUMED); the stick interface chip power is NOT included (not modelled) and must be added',
    physics_bound='No: the stick is link-limited anyway, so only a small slice of tower power is ever useful.',
    new_matter='YES: #378 is not in any filed packet. Interface choices are in sealed options only.')

json.dump(R, open(OUT + 'fixes.json', 'w'), indent=1, default=str)
for k, v in R.items: print(k, v['rows'], '| before', json.dumps(v['before'], default=str)[:160], '| after', json.dumps(v.get('after'), default=str)[:200])
