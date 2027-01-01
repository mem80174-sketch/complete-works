#!/usr/bin/env python3
""" full run: dedicated first-order sims/tests for Q62-Q66 (#382-#386), each worst/mid/best.
Labels: quote (public source), derived (arithmetic on public physics), sim (model; ASSUMED inputs flagged), synthetic (toy data).
No over-unity. Sims are pointers, not proof. Never put these figures in claims."""
import json, math, sys
import numpy as np
from pathlib import Path
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as L
OUT = Path('/workspace/legal/09-new-ideas/full-run-/scratch/rerun/full-run-/step4'); R = []
def rec(name, serves, label, inputs, worst, mid, best, unit, verdict, notes, needs_sim=True):
    R.append(dict(sim=name, serves=serves, label=label, inputs=inputs, worst=worst, mid=mid, best=best, unit=unit, verdict=verdict,
                  notes=notes, needs_sim=needs_sim, over_unity=False, claim_use='never put these figures in claims'))
C = ('worst', 'mid', 'best')

# ===== #382 meteorite-style interlocking microstructure (HWIDMAN1) =====
# Hall-Petch: d_sigma = k / sqrt(d). k ASSUMED 0.5 MPa*m^0.5 (public typical order for steels/Ti); lath/plate spacing worst/mid/best 10/1/0.1 um
k = 0.5; d = {'worst': 10e-6, 'mid': 1e-6, 'best': 0.1e-6}
hp = {c: round(k / math.sqrt(d[c]), 0) for c in C}
rec('sim_q382_hallpetch_', ['#382', 'Q62', 'HWIDMAN1', ''], 'derived (Hall-Petch; k ASSUMED 0.5 MPa m^0.5)', {'k': k, 'spacing_m': d},
    hp['worst'], hp['mid'], hp['best'], 'MPa added yield strength from plate/lath spacing (upper-bound trend)',
    'PARTIAL: finer interlocking plates raise strength; Hall-Petch breaks down below ~10-100 nm; toughness can drop if plates are brittle',
    'Meteorite form needs ~1-100 C per million years; fast routes (controlled-cooling AM, heat treat) give finer laths in Ti-6Al-4V/steels (public). Measure on coupons.')
# crack deflection: tilted interlocking plates force cracks to turn; Faber-Evans-type toughening ratio ASSUMED 1.0/1.5/2.0 (public range for deflection toughening)
rec('sim_q382_crack_deflect_', ['#382', 'HWIDMAN1'], 'sim (ASSUMED toughening ratio from public deflection-model range)', {'ratio': (1.0, 1.5, 2.0)},
    1.0, 1.5, 2.0, 'x fracture toughness vs same alloy without interlocking (pointer)', 'needs_sim: fracture coupons (compact tension) per mat', 'Worst = no gain (plates aligned with crack).')
# anisotropic heat spreading: two-phase plates, conductivity ratio ASSUMED 2/5/10, volume fraction 0.5
an = {}
for c, kr in zip(C, (2.0, 5.0, 10.0)):
    kp = 0.5 * kr + 0.5 * 1.0; ks = 1 / (0.5 / kr + 0.5 / 1.0); an[c] = round(kp / ks, 2)
rec('sim_q382_heat_aniso_', ['#382', 'HWIDMAN1', 'HWIDMAN-HOST1'], 'derived (rule of mixtures parallel vs series; ratio ASSUMED)', {'k_ratio': (2, 5, 10), 'f': 0.5},
    an['worst'], an['mid'], an['best'], 'x along-plate vs across-plate conductivity (steers heat sideways)', 'PASS as a heat-steering spreader if one phase conducts much better',
    'Directs heat toward the cooling paths; total conductivity is not raised beyond the better phase.')

# ===== #383 battery + capacitor hybrid (HHYBCAP1) =====
# public typical ranges (ASSUMED mid values): Li-ion 200 Wh/kg, 1 kW/kg; EDLC 6 Wh/kg, 10 kW/kg; LIC 15 Wh/kg, 5 kW/kg
EB, PB, EC, PC, EL, PL = 200.0, 1000.0, 6.0, 10000.0, 15.0, 5000.0
def masses(par, Pavg=1000.0, hours=1.0, tpk=10.0):
    Ppk = par * Pavg; E = Pavg * hours
    m_batt = max(E / EB, Ppk / PB)
    m_hb = max(E / EB, Pavg / PB); dP = Ppk - Pavg; m_hc = max(dP * tpk / 3600 / EC, dP / PC)
    m_lic = max(E / EL, Ppk / PL)
    return m_batt, m_hb + m_hc, m_lic, Ppk / PB / max(E / EB, Ppk / PB), Pavg / PB / max(E / EB, Pavg / PB)
hy = {}
for c, par in zip(C, (2.0, 5.0, 10.0)):
    mb, mh, ml, cr_b, cr_h = masses(par); hy[c] = {'PAR': par, 'battery_only_kg': round(mb, 2), 'paired_kg': round(mh, 2), 'blended_LIC_kg': round(ml, 2),
                                                 'battery_peak_load_frac_only': round(cr_b, 2), 'battery_peak_load_frac_paired': round(cr_h, 2)}
rec('sim_q383_pair_mass_', ['#383', 'Q63', 'HHYBCAP-PAIR1', ''], 'derived (public typical Wh/kg, kW/kg; 1 kW avg, 1 h, 10 s peaks ASSUMED)',
    {'Li': (EB, PB), 'EDLC': (EC, PC), 'LIC': (EL, PL)}, hy['worst']['paired_kg'] / hy['worst']['battery_only_kg'], round(hy['mid']['paired_kg'] / hy['mid']['battery_only_kg'], 3),
    round(hy['best']['paired_kg'] / hy['best']['battery_only_kg'], 3), 'paired mass / battery-only mass at peak-to-average 2/5/10 (lower is better)',
    'PASS when peaks are tall and short (power-limited); no mass gain when energy-limited, but battery peak stress still drops', json.dumps(hy))
rec('sim_q383_blend_vs_pair_', ['#383', 'HHYBCAP-BLEND1', 'HHYBCAP-PAIR1'], 'derived', {'same': 'as above'},
    round(hy['worst']['blended_LIC_kg'] / hy['worst']['paired_kg'], 2), round(hy['mid']['blended_LIC_kg'] / hy['mid']['paired_kg'], 2), round(hy['best']['blended_LIC_kg'] / hy['best']['paired_kg'], 2),
    'blended one-cell (LIC) mass / paired mass for a 1 h store', 'Paired wins for hour-scale stores; blended LIC fits seconds-to-minutes roles (fewer parts)', 'Role decides: kept as modes.')
rt = {c: round(e, 3) for c, e in zip(C, (0.85 * 0.95, 0.92 * 0.97, 0.95 * 0.98))}
rec('sim_q383_roundtrip_', ['#383', 'HHYBCAP1', '#86'], 'sim (ASSUMED battery 85-95%, capacitor 95-98% round trip)', {}, rt['worst'], rt['mid'], rt['best'],
    'round-trip fraction when a peak passes battery->capacitor->load', 'Loss always counts (<1). Route peaks straight from capacitor when possible.', 'No over-unity.')

# ===== #384 liquid-salt desiccant + evaporative cooling with recharge (HSALTAC1) =====
# regeneration temperature needed ASSUMED 50/60/70 C for LiCl/CaCl2-type (public typical 50-80 C); waste heat sources: rack 40-100 C
need = {'worst': 70.0, 'mid': 60.0, 'best': 50.0}; src = {'chip_rack_40C': 40.0, 'chip_rack_70C': 70.0, 'liquid_cooled_90C': 90.0}
feas = {c: {s: T >= need[c] for s, T in src.items} for c in C}
rec('sim_q384_regen_feasible_', ['#384', 'Q64', 'HSALTAC-WASTE1', ''], 'derived (threshold ASSUMED from public 50-80 C range)', {'need_C': need, 'src_C': src},
    sum(feas['worst'].values), sum(feas['mid'].values), sum(feas['best'].values), 'of 3 waste-heat sources hot enough to recharge the salt',
    'PASS for warm liquid-cooled racks (70-90 C); air-cooled 40 C exhaust is too cool', json.dumps(feas))
# electricity cut: latent share of AC load moved off the compressor x (1 - parasitic fans/pumps share)
lat = (0.3, 0.4, 0.5); par = (0.3, 0.2, 0.1); cut = {c: round(100 * l * (1 - p), 1) for c, l, p in zip(C, lat, par)}
rec('sim_q384_elec_cut_', ['#384', 'HSALTAC1', 'PSALTAC1'], 'sim (latent share and parasitic share ASSUMED)', {'latent_share': lat, 'parasitic_share': par},
    cut['worst'], cut['mid'], cut['best'], '% of AC electricity removed (heat supplied by waste heat, not grid)',
    'PARTIAL: matches the order of the public ~40% pilot only in humid climates with free heat; dry climates gain less',
    'Compare quote: Georgia Power pilot ~40% less electricity (single site). Regeneration heat is not free if it must be made.')
# overnight store: salt concentration difference is a store; capacity needs a sim with real salt data
rec('sim_q384_store_pointer_', ['#384', 'HSALTAC1', '#86', 'HSYLCTL1'], 'pointer', {}, None, None, None, 'kWh(thermal) per m3 concentrated salt', 'needs_sim', 'No figure invented; needs salt property data and a bench.')

# ===== #385 AI that sees/watches video (HAIVISION1) with  gates =====
# tokens/min = 60 * fps * tokens_per_frame; public doc order ~258 tokens/frame at 1 fps (ASSUMED as reference); the change-only selection (#10/#197) keeps 'activity' share
tpf = 258; fps = {'worst': 2.0, 'mid': 1.0, 'best': 1.0}; act = {'worst': 1.0, 'mid': 0.3, 'best': 0.1}
tok = {c: int(60 * fps[c] * tpf * act[c]) for c in C}
rec('sim_q385_tokens_per_min_', ['#385', 'Q65', 'HAIVISION1', '#10', '#197'], 'derived (tokens/frame ~258 public-doc order, ASSUMED; activity ASSUMED)', {'tpf': tpf, 'fps': fps, 'activity': act},
    tok['worst'], tok['mid'], tok['best'], 'vision tokens per minute of video', 'PASS: change-only frame selection (the hold-until-change levers) cuts compute 3-10x on still scenes', 'Busy scenes save little (worst = no saving).')
# privacy: chance a bystander face/plate leaks through n independent redaction layers (on-device detect, blur, retention-off, audit)
pv = L.layered_escape(p_layer=(0.9, 0.97, 0.99), n_layers=(2, 3, 4))
rec('sim_q385_privacy_leak_', ['#385', 'HAIVIS-PRIV1', 'HAIVIS-SURV1', '', '#87'], 'sim (per-layer catch ASSUMED; simlib.layered_escape)', {'p_layer': (0.9, 0.97, 0.99), 'n_layers': (2, 3, 4)},
    pv['worst'], pv['mid'], pv['best'], 'probability a bystander identity passes every redaction layer', 'PASS on paper; layers are not independent -> red-team test', 'Surveillance limit: user-owned sessions only, no bystander face ID, no retention by default.')
# deepfake provenance learner: synthetic features, repeated learning passes -> learning curve (TOY DATA; not a real detector metric)
rng = np.random.default_rng(3960); nF = 8
def make(n, sep):
    y = rng.integers(0, 2, n); X = rng.normal(0, 1, (n, nF)) + (y[:, None] * 2 - 1) * sep * rng.uniform(0.2, 1.0, nF); return X, y
curve = {}
for c, sep in zip(C, (0.05, 0.15, 0.3)):
    Xtr, ytr = make(4000, sep); Xte, yte = make(4000, sep); w = np.zeros(nF); b = 0.0; accs = []
    for p in range(20):
        z = Xtr @ w + b; pr = 1 / (1 + np.exp(-z)); g = pr - ytr; w -= 0.1 * Xtr.T @ g / len(ytr); b -= 0.1 * g.mean
        accs.append(round(float((((Xte @ w + b) > 0) == yte).mean), 3))
    curve[c] = accs
rec('sim_q385_deepfake_learning_curve_', ['#385', 'HAIVIS-DFAKE1', 'HOBS1', ''], 'synthetic (toy separable features; 20 learning passes)', {'separation': (0.05, 0.15, 0.3), 'passes': 20},
    curve['worst'][-1], curve['mid'][-1], curve['best'][-1], 'held-out accuracy after 20 passes (TOY data)', 'Learning curve rises then flattens; real detection needs provenance (content credentials) first, detectors second',
    json.dumps(curve))
rec('sim_q385_nomil_gate_', ['#385', 'HAIVIS-NOMIL1', 'SEAL'], 'rule check', {}, 'gate on', 'gate on', 'gate on', 'civilian-only license + refusal of targeting tasks', 'PASS as a rule; enforcement is legal (counsel) not technical', 'Harmful uses sealed per standing rule.', needs_sim=False)

# ===== #386 self-refilling / self-reshaping wide-and-thin lanes (HSANDLN1) =====
# (a) granular toy: 1-D sandpile across the tray with one deep-wide groove and one shallow-thin groove; loose grains rain in; topple when slope > repose
def sandpile(repose_slope, steps=6000, W=120, seed=1):
    r = np.random.default_rng(seed); h = np.full(W, 20.0)
    h[20:40] -= 8.0   # deep wide groove
    h[70:76] -= 2.0   # shallow thin line
    deep0 = h[20:40].sum; thin0 = h[70:76].sum; land = 0.0
    for _ in range(steps):
        i = r.integers(0, W); h[i] += 0.05; land += 0.05
        for _k in range(30):
            dh = np.diff(h); bad = np.where(np.abs(dh) > repose_slope)[0]
            if len(bad) == 0: break
            for j in bad:
                m = (abs(h[j + 1] - h[j]) - repose_slope) / 2
                if h[j] > h[j + 1]: h[j] -= m; h[j + 1] += m
                else: h[j] += m; h[j + 1] -= m
    per_cell_deep = (h[20:40].sum - deep0) / 20; per_cell_thin = (h[70:76].sum - thin0) / 6; per_cell_flat = (land - (h[20:40].sum - deep0) - (h[70:76].sum - thin0)) / (W - 26)
    return round(per_cell_deep / max(per_cell_flat, 1e-9), 2), round(per_cell_thin / max(per_cell_flat, 1e-9), 2)
sp = {c: sandpile(s) for c, s in zip(C, (math.tan(math.radians(35)), math.tan(math.radians(32)), math.tan(math.radians(30))))}
rec('sim_q386_sandpile_capture_', ['#386', 'Q66', 'HSANDLN-FILL1', ''], 'sim (1-D toppling sandpile; repose 35/32/30 deg public dry-sand range)', {'repose_deg': (35, 32, 30)},
    sp['worst'][0], sp['mid'][0], sp['best'][0], 'x fill per cell in the deep-wide groove vs flat ground (thin-line ratio in notes)',
    'Shows the effect the owner spotted: deep wide lanes collect loose material faster than flat ground; thin lines barely do', json.dumps({c: {'deep_ratio': v[0], 'thin_ratio': v[1]} for c, v in sp.items}))
# (b) carrier lane refill: gap fraction on a lane with gaps opening at rate g and self-refill probability q per step (wide lane) vs refill only at the shaper (once per revolution of N steps)
def gapfrac(g=0.02, q=0.5, N=100, steps=200000, seed=2):
    r = np.random.default_rng(seed); gaps = 0; tot = 0; t = 0
    for s in range(steps):
        if r.random < g: gaps += 1
        if q is None:
            if s % N == 0: gaps = 0
        else:
            gaps -= r.binomial(gaps, q)
        tot += gaps
    return tot / steps
gf = {}
for c, q in zip(C, (0.05, 0.3, 0.8)):
    gw = gapfrac(q=q); gt = gapfrac(q=None); gf[c] = (round(gw, 3), round(gt, 3))
rec('sim_q386_lane_refill_', ['#386', 'HSANDLN-FILL1', 'HSANDLN-SHAPER1', '#81', 'PPA-FS-C'], 'sim (gap rate 2%/step ASSUMED; refill prob per step ASSUMED 0.05/0.3/0.8; thin lane refills only at shaper every 100 steps)',
    {'g': 0.02, 'q': (0.05, 0.3, 0.8), 'N': 100}, gf['worst'][0], gf['mid'][0], gf['best'][0], 'mean open gaps on a self-refilling wide lane (thin-lane value in notes)',
    'PASS if refill is fast: self-refilling wide lanes hold far fewer gaps than lanes fixed only at the shaper', json.dumps(gf))
# (c) wide<->thin switching for coolant/fill lanes: parallel-plate laminar flow Q ~ w^3 at fixed dP; h ~ 1/w (fully developed, Nu const)
sw = {c: (round(r_ ** 3, 2), round(1 / r_, 2)) for c, r_ in zip(C, (1.25, 2.0, 3.0))}
rec('sim_q386_width_switch_', ['#386', 'HSANDLN-COOL1', '#110', '#104'], 'derived (parallel-plate laminar flow, Nu constant)', {'width_ratio_wide_over_thin': (1.25, 2.0, 3.0)},
    sw['worst'][0], sw['mid'][0], sw['best'][0], 'x flow of the wide setting vs thin at the same pressure (heat-transfer coefficient ratio in notes)',
    'PASS as a mode switch: wide = bulk flow / refill, thin = more heat contact per flow; one fixed shaper can toggle between them', json.dumps(sw))
q = L.queue_lever(gain=(0.0, 0.05, 0.15), overhead=(0.03, 0.01, 0.0), n=60000)
rec('sim_q386_queue_', ['#386', 'HSANDLN1', 'HSYLCTL1'], 'sim (simlib.queue_lever; capacity gain from fewer gaps ASSUMED 0/5/15%)', {'gain': (0.0, 0.05, 0.15)},
    q['worst'], q['mid'], q['best'], q['unit'], q['verdict'], 'Gain must be measured on a bench path.')
rec('sim_q386_lane_crosscheck_pointer_', ['#386', '#98', '#102', '#174', '#177', 'PPA-FS-C', 'PPA-16'], 'pointer', {'see': 'COMBINE-.json lane_crosscheck_386'}, None, None, None,
    'combine percentile vs filed lane rows', 'see combine', 'Residual vs filed text: one fixed shaper that rebuilds wide<->thin continuously; wide lanes self-filling ahead of it.')

# =====  Mobius maps for the prism/light work (HMOBIUS1) — real equations ( sim rule) =====
# Gaussian-beam q-parameter through ABCD elements: q' = (A q + B)/(C q + D) is a Mobius map; a chain composes to ONE 2x2 matrix.
def mob(N, seed=5):
    r = np.random.default_rng(seed); Ms = []
    for _ in range(N):
        f = r.uniform(0.05, 0.5); d = r.uniform(0.01, 0.2)
        Ms.append(np.array([[1, d], [0, 1]]) @ np.array([[1, 0], [-1 / f, 1]]))
    q0 = complex(0.0, 0.01); q = q0
    for M in Ms: q = (M[0, 0] * q + M[0, 1]) / (M[1, 0] * q + M[1, 1])
    T = np.eye(2)
    for M in Ms: T = M @ T
    qc = (T[0, 0] * q0 + T[0, 1]) / (T[1, 0] * q0 + T[1, 1])
    return abs(q - qc) / abs(q), N
mo = {c: mob(N) for c, N in zip(C, (3, 10, 100))}
rec('sim__mobius_compose_', ['', 'HMOBIUS1', '#7', '#218', 'PMOBIUS1'], 'derived (ABCD / q-parameter Mobius composition; real equations)', {'elements': (3, 10, 100)},
    float('%.1e' % mo['worst'][0]), float('%.1e' % mo['mid'][0]), float('%.1e' % mo['best'][0]), 'relative error, one composed Mobius map vs element-by-element (3 / 10 / 100 elements)',
    'PASS as a modelling tool: a whole prism/lens chain becomes one 2x2 map, so a design sweep re-evaluates in constant time per beam', 'Paraxial only; aberrations, dispersion and loss need full ray/wave sims (needs_sim).', needs_sim=False)

OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'SIM-RESULTS-.json').write_text(json.dumps(dict(sims=R, hybrid=hy, sandpile=sp, gaps=gf, switch=sw, deepfake_curve=curve, tokens=tok), indent=1, default=str))
(OUT / 'SIM-RESULTS-.json').chmod(0o600)
print('n_sims', len(R))
for r in R: print(r['sim'], r['worst'], r['mid'], r['best'], '|', r['unit'][:70])
