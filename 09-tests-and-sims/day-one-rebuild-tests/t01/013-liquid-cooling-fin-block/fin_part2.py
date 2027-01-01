"""Liquid cooling fin block, part 2: the other kept versions and combination physics.
Run: python3 -P fin_part2.py  (writes results_part2.json)"""
import json, math, os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from coolant import *
from layered import layered, pin_layered
from compare import *
PG = FLUIDS['PG25_35C']; WA = FLUIDS['water_35C']; OIL = FLUIDS['mineral_oil_40C']
OUT = {}
G1 = [(g, t, H) for g in (0.05e-3, 0.075e-3, 0.1e-3, 0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3) for t in (0.05e-3, 0.075e-3, 0.1e-3, 0.15e-3, 0.2e-3, 0.3e-3, 0.4e-3) for H in (1.5e-3, 2e-3, 3e-3, 4e-3, 5e-3, 7e-3)]
GF = [x for x in G1 if x[0] >= 0.2e-3-1e-9 and x[1] >= 0.2e-3-1e-9]
REF = {}
for fn_, f in (('water', WA), ('PG25', PG)):
    REF[fn_+'_filed_single'] = best_at_power(f, single(f, False), GF, 2.0)
    REF[fn_+'_filed_single_split'] = best_at_power(f, single(f, True), GF, 2.0)
    REF[fn_+'_baseline_split'] = best_at_power(f, single(f, True), G1, 2.0)
OUT['reference_at_2W'] = {k: rnd(v) for k, v in REF.items()}

# ---------- Double-layer fins ----------
def two(f, sep, counter, split):
    L = S/2 if split else S; npar = 2 if split else 1
    def lay(geo): return [(geo[0], geo[1], geo[2], sep), (geo[3], geo[4], geo[5], 0.0)]
    def dp(geo, Q):
        Qs = Q/npar; ls = lay(geo); Ns = [int(S/(g+t)) for g, t, H, _ in ls]
        if counter:
            us = [Qs/(N*g*H) for N, (g, t, H, _) in zip(Ns, ls)]
            return sum(channel(f, g, H, L, u)[1] for u, (g, t, H, _) in zip(us, ls)) + 0.75*f['rho']*max(us)**2
        R1 = [channel(f, g, H, L, 0.1)[1]/0.1/(N*g*H) for N, (g, t, H, _) in zip(Ns, ls)]
        tot = sum(1/r for r in R1)
        return max(channel(f, g, H, L, Qs/r/tot/(N*g*H))[1] for r, N, (g, t, H, _) in zip(R1, Ns, ls))
    return Plate(lambda geo, Q: layered(f, lay(geo), L, S, Q, n_par=npar, counter=counter), dp)
# sanity: open same-pitch double layer equals a single fin of the same total height
a = layered(WA, [(0.2e-3, 0.2e-3, 2e-3, 0.0), (0.2e-3, 0.2e-3, 2e-3, 0.0)], S, S, QREF)
b = layered(WA, [(0.2e-3, 0.2e-3, 4e-3, 0.0)], S, S, QREF)
OUT['sanity_same_pitch_open_double_vs_single'] = dict(double=round(a['R_fluid'], 6), single=round(b['R_fluid'], 6), heat_check=round(a['heat_check'], 6))
low = [(g, t, H) for g in (0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3) for t in (0.2e-3, 0.3e-3) for H in (0.5e-3, 0.75e-3, 1e-3, 1.5e-3, 2e-3, 3e-3)]
up = [(g, t, H) for g in (0.2e-3, 0.3e-3, 0.4e-3, 0.6e-3) for t in (0.2e-3, 0.3e-3) for H in (1e-3, 2e-3, 3e-3, 5e-3, 7e-3)]
geos = [x+y for x in low for y in up]
dl = {}
for fn_, f in (('water', WA), ('PG25', PG)):
    for split in (False, True):
        ref = REF[fn_+('_filed_single_split' if split else '_filed_single')]['R']
        for name, sep, counter in (('open_stepped', 0.0, False), ('separator_parallel', 0.3e-3, False), ('separator_counterflow_two_pass', 0.3e-3, True)):
            gg = geos
            p = best_at_power(f, two(f, sep, counter, split), gg, 2.0)
            q = rnd(p); q['vs_filed_single_pct'] = round(100*(p['R']/ref-1), 2)
            q['vs_baseline_pct'] = round(100*(p['R']/REF[fn_+'_baseline_split']['R']-1), 2)
            dl[f"{fn_}_{name}_{'split' if split else 'endtoend'}"] = q
    # same counterflow option offered to the market baseline with its finer fins
    bl = [(g, t, H) for g in (0.1e-3, 0.15e-3, 0.2e-3, 0.3e-3) for t in (0.1e-3, 0.15e-3, 0.2e-3) for H in (0.5e-3, 1e-3, 1.5e-3, 2e-3)]
    bu = [(g, t, H) for g in (0.1e-3, 0.15e-3, 0.2e-3, 0.3e-3) for t in (0.1e-3, 0.15e-3, 0.2e-3) for H in (2e-3, 3e-3, 5e-3)]
    bg = [x+y for x in bl for y in bu if x[2]+y[2] <= 7e-3+1e-9]
    q = best_at_power(f, two(f, 0.3e-3, True, True), bg, 2.0)
    fq = dl[f'{fn_}_separator_counterflow_two_pass_split']
    dl[f'{fn_}_baseline_with_same_counterflow_double_layer_split'] = rnd(q) if q['R'] < fq['R'] else dict(fq, note='same design as the filed counterflow double layer')
    # sensitivity: separator thickness and turn loss
    for sep in (0.2e-3, 0.5e-3):
        g0 = tuple(v/1e3 for v in fq['geo_mm'])
        dl[f'{fn_}_counterflow_split_separator_{sep*1e3:.1f}mm'] = rnd(best_at_power(f, two(f, sep, True, True), [g0], 2.0))
    for Pw_ in (1.0, 4.0):
        g0 = tuple(v/1e3 for v in fq['geo_mm'])
        near = [g for g in geos if abs(g[0]-g0[0]) < 1e-9 and abs(g[1]-g0[1]) < 1e-9 and abs(g[3]-g0[3]) < 1e-9]
        cc = best_at_power(f, two(f, 0.3e-3, True, True), near, Pw_); bb = best_at_power(f, single(f, True), G1, Pw_)
        dl[f'{fn_}_counterflow_split_at_{Pw_}W'] = dict(double=round(cc['R'], 6), baseline=round(bb['R'], 6))
OUT['double_layer_at_2W'] = dl

# ---------- Hybrid plates: series zones and side-by-side zones ----------
# Shaped zones have no valid correlation. Test whether mixing a shaped zone with a plain zone beats using the shaped zone everywhere.
def series(f, geo, Q, hm, fm, frac, split=True):
    g, t, H = geo; L = S/2 if split else S; npar = 2 if split else 1
    N = int(S/(g+t)); u = Q/npar/(N*g*H)
    h1, d1, Re, _ = channel(f, g, H, L*frac, u, 0.5, hm, fm)
    h2, d2, _, _ = channel(f, g, H, L*(1-frac), u, 0.5)
    # effective conductance of the two zones in series along the flow (zone-weighted)
    e1 = 1/(1/fin_eta(h1, 390, t, H)/h1); e2 = h2*fin_eta(h2, 390, t, H)
    heff = frac*e1 + (1-frac)*e2
    Ae = N*L*(g+2*H)*npar; mcp = f['rho']*f['cp']*Q
    return dict(R_fluid=1/mcp + 1/(heff*Ae), dp=d1+d2, Re=Re)
hy = {}
for hm, fm in ((1.5, 1.5), (2.0, 2.0), (2.0, 3.0), (1.3, 1.1)):
    row = {}
    for frac in (0.05, 0.25, 0.5, 0.75, 0.95):
        mk = Plate(lambda geo, Q, frac=frac: series(WA, geo, Q, hm, fm, frac), lambda geo, Q, frac=frac: series(WA, geo, Q, hm, fm, frac)['dp'])
        row[f'shaped_fraction_{frac}'] = round(best_at_power(WA, mk, GF, 2.0)['R'], 6)
    hy[f'h{hm}_f{fm}'] = row
OUT['hybrid_series_water_split_2W'] = hy

# ---------- Oil: tall elliptical pins ----------
GO = [(g, t, H) for g in (0.1e-3, 0.15e-3, 0.2e-3, 0.3e-3, 0.5e-3, 0.8e-3) for t in (0.1e-3, 0.15e-3, 0.2e-3, 0.3e-3) for H in (3e-3, 5e-3, 7e-3, 10e-3, 15e-3, 25e-3) if H <= (7e-3 if min(g, t) < 0.2e-3 else 25e-3)+1e-9]
GOf = [x for x in GO if x[0] >= 0.2e-3-1e-9 and x[1] >= 0.2e-3-1e-9]
oil = {}
op = best_at_power(OIL, single(OIL, True), GO, 2.0); oil['oil_plate_fin_split_market'] = rnd(op)
oil['oil_plate_fin_split_0.2mm'] = rnd(best_at_power(OIL, single(OIL, True), GOf, 2.0))
pins = [(d, st, H) for d in (0.2e-3, 0.3e-3, 0.5e-3, 0.8e-3, 1.2e-3) for st in (1.5, 2.0, 2.5) for H in (3e-3, 5e-3, 10e-3, 20e-3, 40e-3, 60e-3)]
def pinmk(eh, ed, split=True):
    L = S/2 if split else S; n = 2 if split else 1
    return Plate(lambda geo, Q: pin_layered(OIL, geo[0], geo[1]*geo[0], geo[1]*geo[0], geo[2], L, S, Q, n_par=n, ellip_h=eh, ellip_dp=ed),
                 lambda geo, Q: pin_bank(OIL, geo[0], geo[1]*geo[0], geo[1]*geo[0], geo[2], L, S, Q/n, ellip_h=eh, ellip_dp=ed)['dp'])
for eh, ed in ((1.0, 1.0), (1.2, 0.6), (1.4, 0.5), (2.0, 0.5)):
    oil[f'oil_pins_split_h{eh}_dp{ed}'] = rnd(best_at_power(OIL, pinmk(eh, ed), pins, 2.0))
oil['oil_pins_endtoend_round'] = rnd(best_at_power(OIL, pinmk(1.0, 1.0, False), pins, 2.0))
oil['breakeven_elliptical_h_multiplier_vs_oil_plate_dp0.5'] = breakeven(lambda m: best_at_power(OIL, pinmk(m, 0.5), pins, 2.0)['R'], op['R'], n=10)
oil['breakeven_elliptical_h_multiplier_vs_oil_plate_dp1.0'] = breakeven(lambda m: best_at_power(OIL, pinmk(m, 1.0), pins, 2.0)['R'], op['R'], n=10)
oil['PG25_baseline_same_power'] = rnd(REF['PG25_baseline_split'])
OUT['oil_pins_at_2W'] = oil

# ---------- Fuels as coolants ----------
fu = {}
GFu = [(g, t, H) for g in (0.2e-3, 0.25e-3, 0.3e-3, 0.5e-3) for t in (0.2e-3, 0.3e-3) for H in (2e-3, 3e-3, 4e-3, 5e-3, 7e-3, 10e-3, 15e-3)]
for k in FLUIDS:
    fu[k] = rnd(best_at_power(FLUIDS[k], single(FLUIDS[k], True), GFu, 2.0))
fu['flash_point_C_public'] = {'diesel_ULSD': '52 minimum (ASTM D975 No. 2)', 'HVO': 'above 61 (EN 15940)', 'methanol': 'about 11', 'water and PG25': 'none'}
OUT['fuels_as_coolant_at_2W'] = fu

# ---------- Pump-free ----------
pf = {}
Pw = INP['job_W']; g0 = 9.81; beta = WA['beta']
GT = [(g, 0.2e-3, H) for g in (0.3e-3, 0.5e-3, 0.8e-3, 1.2e-3, 2e-3) for H in (3e-3, 5e-3, 8e-3, 12e-3, 20e-3)]
mk = single(WA, True)
for dz in (0.1, 0.3, 0.5, 1.0, 2.0):
    for loopshare in (0.1, 1.0):
        best = None
        for geo in GT:
            lo, hi = lpm(0.005), lpm(5)
            for _ in range(40):
                Q = math.sqrt(lo*hi); dT = Pw/(WA['rho']*WA['cp']*Q)
                head = WA['rho']*g0*beta*dT*dz
                need = mk.dp(geo, Q) + loopshare*loop_dp(Q, WA)
                if head > need: lo = Q
                else: hi = Q
            r = mk(geo, Q); dT = Pw/(WA['rho']*WA['cp']*Q)
            R = total_R(r['R_fluid'])
            if best is None or R < best['R']: best = dict(R=R, Q_lpm=Q*60000, loop_rise_K=dT, head_Pa=WA['rho']*g0*beta*dT*dz, geo=geo)
        pf[f'single_phase_thermosiphon_dz{dz}m_loop{loopshare}'] = rnd(best)
ref = REF['water_filed_single_split']
pf['pumped_reference_R_at_2W_water_split'] = round(ref['R'], 6)
Th, Tc = 273.15+60, 273.15+35
need_hyd = ref['P_el']*INP['pump_eff']
pf['carnot_fraction_60C_to_35C'] = round(1-Tc/Th, 4)
pf['hydraulic_W_needed_for_pumped_point'] = round(need_hyd, 3)
pf['breakeven_heat_to_flow_efficiency'] = round(need_hyd/Pw, 6)
# two-phase thermosiphon bound: vapour column lift. Public loop thermosiphons for data-centre chips exist.
pf['two_phase_note'] = 'A public two-phase loop thermosiphon is the standard pump-free alternative. Its driving head is about rho_liquid*g*dz, roughly 3 kPa at 0.3 m of water, far above the single-phase buoyancy head.'
pf['two_phase_head_Pa_dz0.3m'] = round(WA['rho']*g0*0.3)
pf['note_compression_chambers'] = 'A closed chamber returns at most the work put into it; it adds no head without an energy input (first law).'
OUT['pump_free'] = pf

# ---------- Wrapped two-sided fins ----------
tw = {}
for P_el in (1.0, 2.0, 4.0):
    one = best_at_power(WA, single(WA, True), GF, P_el)
    half = best_at_power(WA, single(WA, True), GF, P_el/2)
    base = best_at_power(WA, single(WA, True), G1, P_el)
    bhalf = best_at_power(WA, single(WA, True), G1, P_el/2)
    tw[f'P{P_el}W'] = dict(one_face=round(one['R'], 6), two_faces=round(half['R']/2, 6), baseline_one_face=round(base['R'], 6), baseline_two_faces=round(bhalf['R']/2, 6))
OUT['two_sided'] = tw

# ---------- Spreading and TIM (seed, films) ----------
sp = {}
Rfl = ref['R_fluid']
for src in (0.02, 0.03, 0.045):
    sp[f'source_{int(src*1000)}mm'] = {f'k{k}': round(total_R(Rfl, kf=k, src=src), 5) for k in (390, 600, 1000, 1500, 2000)}
# TIM needed for the filed block to match the baseline
tgt = REF['water_baseline_split']['R']
need = (tgt - (ref['R'] - INP['tim_m2KW']/A))*A
sp['TIM_needed_for_filed_split_to_match_baseline_mm2KW'] = round(need*1e6, 2)
OUT['spreading_and_tim'] = sp

T0 = 273.15+20
OUT['reuse'] = {f'outlet_{T}C': dict(exergy_fraction=round(1-T0/(273.15+T), 4)) for T in (45, 60, 80)}
OUT['riblets'] = dict(max_channel_Re_at_4lpm=round(layered(WA, [(0.2e-3, 0.2e-3, 3e-3, 0.0)], S/2, S, lpm(4), n_par=2)['Re']))
OUT['pump_energy_cost'] = dict(usd_per_W_year=round(8.766*INP['electricity_usd_per_kWh'], 3))
# copper mass
def mass(geo): g, t, H = geo; return 8960*(A*INP['base_t_m'] + A*H*t/(g+t))
OUT['copper_mass_kg'] = {k: round(mass(v['geo']), 3) for k, v in REF.items()}
json.dump(OUT, open(os.path.join(HERE, 'results_part2.json'), 'w'), indent=1)
print('done')
