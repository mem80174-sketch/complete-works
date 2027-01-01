"""Rubik's-cube light-trap rooms (/) + shape/material/reflector sweep (), merged with W11 ().
First-order, model-only, needs bench. ASSUMED values are labeled. Public anchors cited in RESULTS-.md.
Uses: U1 light trap/register (optical), U2 cooling (reuses registered / shape+duct results),
U3 tiling/packing, U4 doors/routing (neighbour count, hops), U5 moving cells (actuator speed vs need),
U6 KV/cache rooms (virtual), U7 identification/crosstalk containment."""
import json, math, itertools, collections
CASES = ('worst', 'mid', 'best')
REG = '/workspace/legal/09-new-ideas/full-run-/scratch/rerun/run-gpu-block-/step4/'
SH42 = json.load(open(REG + 'SIM-SHAPES-.json'))
WC43 = json.load(open(REG + 'SIM-WATERCUBE-.json'))

# ---------- geometry: wall area at unit volume ----------
def area_unit_volume(shape, hollow=0.0):
    """Surface area of a room of volume 1 (aspect chosen near-optimal). hollow = volume share of a central
    tube (coolant / light pipe) which adds inner wall area and removes that volume."""
    if shape == 'cube': a = 6.0
    elif shape in ('hex', 'honeycomb'):   # regular hex prism, h = sqrt(3)*s (area-optimal)
        s = (1 / (1.5 * math.sqrt(3) * math.sqrt(3))) ** (1 / 3); h = math.sqrt(3) * s
        a = 2 * 1.5 * math.sqrt(3) * s * s + 6 * s * h
    elif shape == 'capsule':              # cylinder length 2r + two hemispheres
        r = (1 / (2 * math.pi + 4 / 3 * math.pi)) ** (1 / 3); a = 2 * math.pi * r * 2 * r + 4 * math.pi * r * r
    elif shape == 'hex_capsule':          # hex prism with domed caps: ~5-10% volume loss () -> modelled as hex*0.97 area
        a = area_unit_volume('hex') * 0.97
    elif shape == 'sphere_ref': a = (36 * math.pi) ** (1 / 3)
    else: raise ValueError(shape)
    if hollow:
        # inner tube along the long axis, radius from volume share; height ~1 (unit-volume room)
        r_in = math.sqrt(hollow / math.pi); a = a / (1 - hollow) ** (2 / 3) + 2 * math.pi * r_in
    return a

SHAPES = ['cube', 'hex', 'honeycomb', 'capsule', 'hex_capsule']
HOLLOW = [0.0, 0.05, 0.10, 0.15]
EDGES = {'cube': 12, 'hex': 18, 'honeycomb': 18, 'capsule': 0, 'hex_capsule': 12}   # sharp edges (dead / scatter zones)
TILE3D = {'cube': 1.0, 'hex': 1.0, 'honeycomb': 1.0, 'capsule': 0.70, 'hex_capsule': 0.93}  # capsule: ~0.70 ASSUMED (sphero-cylinder random-ish packing, public range 0.6-0.75); hex_capsule from  dome loss
NEIGH = {'cube': 6, 'hex': 8, 'honeycomb': 8, 'capsule': 6, 'hex_capsule': 8}
RUBIK_TURNABLE = {'cube': True, 'hex': False, 'honeycomb': False, 'capsule': False, 'hex_capsule': False}

# materials: wall reflectance rho, wall transmission T (leak to neighbour), registers light? (PIN catch)
MATS = {
    'clear (glass/SiN, no coating)':        dict(rho=(0.04, 0.04, 0.04), T=(0.95, 0.93, 0.90)),
    'opaque absorbing (black)':             dict(rho=(0.08, 0.05, 0.03), T=(1e-4, 1e-5, 1e-6)),
    'opaque reflective (metal, Ag/Au)':     dict(rho=(0.95, 0.97, 0.98), T=(1e-4, 1e-5, 1e-6)),
    'opaque diffuse white (PTFE-like)':     dict(rho=(0.95, 0.98, 0.99), T=(1e-3, 1e-4, 1e-5)),
    'mixed: clear core + reflective shell': dict(rho=(0.96, 0.98, 0.99), T=(1e-4, 1e-5, 1e-6)),   # TIR core + coated shell; ASSUMED rho slightly above bare metal
    'mixed: clear core + dielectric mirror':dict(rho=(0.98, 0.99, 0.995), T=(1e-3, 1e-4, 1e-5)),
}
# reflector placement
PLACE = {
    'none (material only)':           dict(conc=1.0, back=0.0, face_share=0.0),
    'all faces':                      dict(conc=1.0, back=0.0, face_share=1.0),
    'faces, not corners/edges':       dict(conc=1.0, back=0.0, face_share=0.9),
    'corners only (corner-cube retro)':dict(conc=1.0, back=0.5, face_share=0.1),  # retro sends light back to the entry port (#117 'bounced back')
    'catch-point concentrator (CPC) at PIN': dict(conc=(2, 4, 6), back=0.0, face_share=0.0),
    'all faces + CPC at PIN':         dict(conc=(2, 4, 6), back=0.0, face_share=1.0),
}
FD0 = 0.02     # PIN detector area share of a cube's wall (ASSUMED), fixed physical size
FA0 = 0.02     # entry aperture share (ASSUMED)

def cavity_capture(shape, hollow, mat, place, ci, channel_open=0.0):
    """Integrating-cavity balance (public): P_det = fd_eff / (fd_eff + fa_eff + (1-rho_eff)*rest + T_leak*rest).
    Rounder rooms have less wall per volume, so a fixed PIN covers a bigger share."""
    A = area_unit_volume(shape, hollow); Acube = 6.0
    fd = FD0 * Acube / A; fa = FA0 * Acube / A + channel_open
    m = MATS[mat]; p = PLACE[place]
    rho_mat = m['rho'][ci]; T = m['T'][ci]
    rho_ref = (0.95, 0.97, 0.98)[ci]
    rho = p['face_share'] * max(rho_mat, rho_ref) + (1 - p['face_share']) * rho_mat
    if p['face_share'] > 0: T = min(T, 1e-4)   # a coated face also blocks leak
    conc = p['conc'][ci] if isinstance(p['conc'], tuple) else p['conc']
    fd_eff = min(0.5, fd * conc)
    edge_loss = EDGES[shape] * (0.002, 0.001, 0.0005)[ci]   # ASSUMED scatter/absorption per sharp edge
    rest = max(0.0, 1 - fd - fa)
    loss_wall = (1 - rho) * rest + edge_loss
    leak = T * rest
    back = p['back']
    denom = fd_eff + fa * (1 + 4 * back) + loss_wall + leak
    pd = fd_eff / denom; pleak = leak / denom; pport = fa * (1 + 4 * back) / denom
    return dict(capture=pd, leak_to_neighbour=pleak, out_port=pport, wall_loss=loss_wall / denom)

def xtalk_dB(leak):
    return 10 * math.log10(max(leak, 1e-12))

# ---------- U1 light trap sweep ----------
def sweep_light:
    rows = []
    for sh, h, mat, pl in itertools.product(SHAPES, HOLLOW, MATS, PLACE):
        for chan in (0.0, 0.02):   # channels/tunnels through the room: light-tight baffled (0) vs open (2% extra aperture)
            r = {c: cavity_capture(sh, h, mat, pl, i, chan) for i, c in enumerate(CASES)}
            rows.append(dict(shape=sh, hollow=h, material=mat, reflector=pl, channel_open=chan,
                             capture=[r[c]['capture'] for c in CASES], leak=[r[c]['leak_to_neighbour'] for c in CASES],
                             out_port=[r[c]['out_port'] for c in CASES]))
    rows.sort(key=lambda x: -x['capture'][1])
    return rows

# energy recovered from caught leftovers (registered + converted)
def light_energy(capture_mid_row):
    out = {}
    for i, c in enumerate(CASES):
        lost = (0.29, 0.37, 0.50)[i]          # demux insertion loss 1.5-3 dB as share of optical power (public range for AWG/thin-film)
        stray = (0.2, 0.3, 0.4)[i]            # ASSUMED share of lost light that escapes as free stray light into the room
        ppc = (0.30, 0.45, 0.55)[i]           # photonic power converter efficiency (public range, 1.3-1.55 um InGaAs)
        wpe = (0.10, 0.15, 0.20)[i]           # laser wall-plug efficiency (public range)
        laser_share = (0.3, 0.4, 0.5)[i]      # ASSUMED laser share of optical-link pJ/b
        cap = capture_mid_row['capture'][i]
        saved = laser_share * wpe * lost * stray * cap * ppc
        out[c] = dict(link_energy_saved_frac=saved, caught_light_share=lost * stray * cap)
    return out

# ---------- U2 cooling, reusing registered results ----------
def cooling_rank:
    bodies = SH42['bodies']
    ducts = WC43['ducts']
    best_body = {}
    for b in bodies:
        key = (b['body'], b['hollow'])
        best_body[key] = b['edge_cooled_max_dist']
    rows = []
    for sh in SHAPES:
        base = {'cube': 'square', 'hex': 'hex', 'honeycomb': 'hex', 'capsule': 'capsule_2to1', 'hex_capsule': 'hex_capsule'}[sh]
        for h in HOLLOW:
            d = best_body[(base, h)]
            rows.append(dict(shape=sh, hollow=h, edge_cooled_max_dist=d, source='SIM-SHAPES- bodies'))
    rows.sort(key=lambda r: r['edge_cooled_max_dist'])
    duct_rank = sorted(ducts, key=lambda d: -d['thermal_per_pump'])
    surf = 'water plates: louvered/wavy + dimples+pimples ("both") top ( tiers C); rifling only in metal tubes; silicon: wavy/pin-ellip + both'
    return dict(body=rows, ducts=[(d['shape'], d['thermal_per_pump']) for d in duct_rank], surfaces=surf)

# ---------- U4 doors / routing hops ----------
def lattice_hops(kind, n=8):
    cells = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
    S = set(cells)
    if kind == 6:
        nb = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    else:   # hex-prism stack: axial hex coords in-plane (6) + up/down (2)
        nb = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(1,-1,0),(-1,1,0),(0,0,1),(0,0,-1)]
    src = (n // 2, n // 2, n // 2)
    dist = {src: 0}; q = collections.deque([src])
    while q:
        c = q.popleft
        for d in nb:
            m = (c[0]+d[0], c[1]+d[1], c[2]+d[2])
            if m in S and m not in dist: dist[m] = dist[c] + 1; q.append(m)
    v = list(dist.values); return dict(mean=sum(v)/len(v), max=max(v), cells=len(v))

# ---------- U5 moving parts: speed vs need ----------
ACT = {   # switching / move time, seconds (public typical ranges unless ASSUMED)
    'physical cube turn (micro-motor, mm cells) ASSUMED': (0.1, 0.03, 0.01),
    'MEMS mirror / MEMS optical circuit switch': (0.02, 0.01, 0.003),
    'liquid-crystal (LCoS) steering': (0.1, 0.05, 0.01),
    'thermo-optic Si switch': (1e-4, 2e-5, 1e-5),
    'electro-optic / carrier-injection Si switch': (1e-8, 5e-9, 1e-9),
    'SOA gate / PIN-diode switch': (5e-9, 2e-9, 1e-9),
    'electronic door (page-table remap / crossbar)': (1e-6, 1e-7, 1e-8),
}
NEED = {  # decode timescales (Qwen3-8B class); per-sequence step ASSUMED 5-50 ms in batched serving
    'per-packet re-route (flit, ~10 ns)': 1e-8,
    'per-layer KV read window': (50e-3/36, 20e-3/36, 5e-3/36),
    'per-token decode step': (50e-3, 20e-3, 5e-3),
    'KV compaction cadence (every 128 steps, TriAttention)': (128*50e-3, 128*20e-3, 128*5e-3),
    'workload phase change (prefill<->decode, model swap)': (10.0, 1.0, 0.5),
}
def speed_table:
    out = {}
    for a, ts in ACT.items:
        row = {}
        for n, need in NEED.items:
            fits = []
            for i in range(3):
                nd = need[i] if isinstance(need, tuple) else need
                fits.append(ts[i] <= 0.1 * nd)   # rule: a move must take <=10% of the window it serves
            row[n] = fits
        out[a] = row
    return out

# ---------- U6 KV rooms (virtual): tailored vs one-size ----------
def kv_rooms(paged_grid):
    tri = paged_grid['order|B3072|k128|S16|rho0.5']; hole16 = paged_grid['hole|B3072|k16|S16|rho0.5']
    B, W = 3072, 128
    one_size = tri['peak_slots']
    tailored = 4 + W + math.ceil((B - 4) / 16) * 16          # sink room + reused recent ring room + compacted heavy room
    tailored_k16 = 4 + 16 + math.ceil((B - 4) / 16) * 16
    # per-head tailored budgets (TriAttention's own open question; Ada-KV/PyramidKV public): accuracy needs bench
    return dict(one_size_peak_slots=one_size, tailored_peak_slots=tailored, tailored_k16_peak_slots=tailored_k16,
                tailored_gain=one_size / tailored, tailored_k16_gain=one_size / tailored_k16,
                slides_note='a slide (whole-room remap) is zero-copy but frees a room only if every slot in it is dead or every slot moves together; after ~90% eviction almost no room is all-alive, so doors (token moves) still do the freeing',
                hole16_peak_slots=hole16['peak_slots'])

def improve_loop(score_fn, choices, start, max_rounds=20):
    """Coordinate-descent 'loop to max': change one dimension at a time to its best value; stop when a full
    round changes nothing (fixed point)."""
    cur = dict(start); hist = []
    for rnd in range(1, max_rounds + 1):
        changed = False
        for dim, opts in choices.items:
            best = max(opts, key=lambda o: score_fn({**cur, dim: o}))
            if best != cur[dim] and score_fn({**cur, dim: best}) > score_fn(cur) + 1e-12:
                cur[dim] = best; changed = True
        hist.append(dict(round=rnd, state=dict(cur), score=score_fn(cur)))
        if not changed: break
    return dict(final=cur, rounds=len(hist), history=hist)

def main:
    out = {}
    light = sweep_light; out['light_sweep_top'] = light[:25]; out['light_sweep_n'] = len(light)
    out['light_sweep_bottom'] = light[-10:]
    # per-material and per-placement best (keeps the losers ranked)
    out['by_material'] = {m: next(r for r in light if r['material'] == m and r['reflector'] == 'none (material only)' and r['shape'] == 'cube' and r['hollow'] == 0 and r['channel_open'] == 0) for m in MATS}
    out['by_material_best_any'] = {m: max((r for r in light if r['material'] == m), key=lambda r: r['capture'][1]) for m in MATS}
    out['by_reflector'] = {p: next(r for r in light if r['reflector'] == p and r['material'] == 'clear (glass/SiN, no coating)' and r['shape'] == 'cube' and r['hollow'] == 0 and r['channel_open'] == 0) for p in PLACE}
    out['by_reflector_best_any'] = {p: max((r for r in light if r['reflector'] == p), key=lambda r: r['capture'][1]) for p in PLACE}
    out['channels'] = {c: next(r for r in light if r['channel_open'] == c and r['shape'] == 'capsule' and r['hollow'] == 0 and r['material'] == 'mixed: clear core + dielectric mirror' and r['reflector'] == 'catch-point concentrator (CPC) at PIN') for c in (0.0, 0.02)}
    out['by_shape'] = {s: max((r for r in light if r['shape'] == s), key=lambda r: r['capture'][1]) for s in SHAPES}
    out['light_energy_best'] = light_energy(light[0])
    out['cooling'] = cooling_rank
    out['hops'] = {'cube lattice (6 doors)': lattice_hops(6), 'hex-prism lattice (8 doors)': lattice_hops(8)}
    out['speed'] = speed_table
    pg = json.load(open('PAGED-GRID-.json'))
    out['kv_rooms'] = kv_rooms(pg)
    # loop-to-max for each use (light trap; light trap + cooling + tiling combined)
    ch = dict(shape=SHAPES, hollow=HOLLOW, material=list(MATS), reflector=list(PLACE), channel_open=[0.0, 0.02])
    def s_light(c): return cavity_capture(c['shape'], c['hollow'], c['material'], c['reflector'], 1, c['channel_open'])['capture']
    cool = {(r['shape'], r['hollow']): r['edge_cooled_max_dist'] for r in out['cooling']['body']}
    def s_combined(c):   # ASSUMED weights: light 0.4, cooling 0.3, tiling 0.2, doors 0.1 (rank-weights; open to the pick)
        L = s_light(c); C = 1 / cool[(c['shape'], c['hollow'])] / 2.5; T = TILE3D[c['shape']]; D = NEIGH[c['shape']] / 8
        return 0.4 * L / 0.6 + 0.3 * C + 0.2 * T + 0.1 * D
    def s_rubik(c):      # Rubik-turnable rooms only (physical moving version)
        return s_combined(c) if RUBIK_TURNABLE[c['shape']] else -1
    start = dict(shape='cube', hollow=0.0, material='clear (glass/SiN, no coating)', reflector='none (material only)', channel_open=0.02)
    out['loop_light'] = improve_loop(s_light, ch, start)
    out['loop_combined'] = improve_loop(s_combined, ch, start)
    out['loop_rubik_physical'] = improve_loop(s_rubik, ch, start)
    # full ranking per use with losers kept (combined score)
    allc = [dict(zip(ch, v)) for v in itertools.product(*ch.values)]
    for c in allc: c['score_combined'] = s_combined(c); c['capture_mid'] = s_light(c)
    allc.sort(key=lambda c: -c['score_combined'])
    out['combined_rank_top'] = allc[:15]; out['combined_rank_bottom'] = allc[-5:]; out['n_configs'] = len(allc)
    # tiers
    out['tiers'] = dict(
        C='one-setup-fits-all rooms: cube cells, opaque absorbing walls, baffled channels, electronic doors only (no moving parts); KV: one block size (S=16) with TriAttention-class compaction',
        M='tailored rooms by function (sink / recent ring / heavy / archive), mixed clear-core + reflective shell, CPC at PIN, hex-prism cells where no turning is needed; doors = EO/PIN switches',
        P='tailored rooms + loop-max winner per use, hollow core where cooling wins, Rubik-turnable cube cells only for slow (seconds) reconfiguration of modules/routes, all data doors virtual (switched) in ns; registered leftovers feed monitors/ID and #117/#118 recapture')
    out['tests'] = dict(
        capsule_less_wall_than_cube=area_unit_volume('capsule') < area_unit_volume('cube'),
        sphere_is_min=area_unit_volume('sphere_ref') < min(area_unit_volume(s) for s in SHAPES),
        clear_walls_leak_most=out['by_material']['clear (glass/SiN, no coating)']['leak'][1] > 0.1,
        retro_corners_worse_than_faces=out['by_reflector']['corners only (corner-cube retro)']['capture'][1] < out['by_reflector']['all faces']['capture'][1],
        capture_le_1=all(0 <= r['capture'][i] <= 1 for r in light for i in range(3)),
        loops_converged=all(out[k]['rounds'] < 20 for k in ('loop_light', 'loop_combined', 'loop_rubik_physical')),
        physical_turn_too_slow_for_token=not any(out['speed']['physical cube turn (micro-motor, mm cells) ASSUMED']['per-token decode step']),
        no_over_unity=all(v['link_energy_saved_frac'] < 0.05 for v in out['light_energy_best'].values),
        hex_fewer_hops=out['hops']['hex-prism lattice (8 doors)']['mean'] < out['hops']['cube lattice (6 doors)']['mean'])
    json.dump(out, open('SIM-CUBE-.json', 'w'), indent=1)
    return out

if __name__ == '__main__':
    o = main
    print(o['tests'])
    for r in o['light_sweep_top'][:6]: print('L', r['shape'], r['hollow'], r['material'], r['reflector'], r['channel_open'], [round(x, 3) for x in r['capture']], [f'{x:.1e}' for x in r['leak']])
    for m, r in o['by_material'].items: print('M', m, [round(x, 3) for x in r['capture']], [f'{x:.1e}' for x in r['leak']])
    for m, r in o['by_reflector'].items: print('R', m, [round(x, 3) for x in r['capture']], [f'{x:.1e}' for x in r['leak']])
    for m, r in o['channels'].items: print('CH', m, [round(x, 3) for x in r['capture']])
    for m, r in o['by_shape'].items: print('S', m, [round(x, 3) for x in r['capture']])
    print('E', o['light_energy_best']); print('H', o['hops']); print('KV', o['kv_rooms'])
    for k in ('loop_light', 'loop_combined', 'loop_rubik_physical'): print(k, o[k]['rounds'], o[k]['final'])
    print('cool', o['cooling']['body'][:8], o['cooling']['ducts'][:3])
    for a, row in o['speed'].items: print('SP', a, {n: v for n, v in row.items})
