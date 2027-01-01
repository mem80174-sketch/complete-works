#!/usr/bin/env python3
# VISION-062-HARD-RUN-DEC11: simulation-only hard design sweep for Vision (062 / #385).
# . Public material only. No claim work, no packet edits.
# Nothing built, filed, sent or posted. Every result is a paper model and needs a prototype.
# Labels: PUBLISHED (as printed by a named source), DERIVED (arithmetic on published or textbook relations),
# MODELED (output of this script), ASSUMED (input chosen for a sweep).
# Builds on ../../CEILING-UPGRADE-PASS-DEC11/sims/ceiling_upgrades_dec11.py (same gate model, same seed for module 5).
# Eye-anatomy features from ../../bait-step4-/RESULTS-.md ( add-on) and EYES-.json.
# Rerun: python3 sims/vision_062_hard_run.py   (numpy, scipy). Seeded; output is deterministic.
import json, math, os, itertools
import numpy as np
from scipy.special import j1
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', 'results'); os.makedirs(R, exist_ok=True)
def g(x): return float(f"{x:.6g}")
OUT = {'labels': 'PUBLISHED / DERIVED / MODELED / ASSUMED as tagged in each key'}
c_light = 299792458.0
PX_W, PX_H = 1280, 720          # PUBLISHED IMX636 array size (used in prior run)
P_PERIPH_mW = 60.0              # mid of PUBLISHED IMX636 50-70 mW typical
PRIOR = dict(quiet_gate_only=0.110985, quiet_single_fallback=0.112109, quiet_overhead=0.001124,
             busy_fallback=1.00978, stereo4_5m=0.0144338, fused_1m=0.000499467, fused_5m=0.00865642)
OUT['prior_figures_carried_in_MODELED_prior_run'] = PRIOR

# ====================== shared geometry helpers ======================
def unit(v): v = np.asarray(v, float); return v / np.linalg.norm(v, axis=-1, keepdims=True)
PHI = (1 + 5 ** 0.5) / 2
def ico_verts:
    v = []
    for a in (-1, 1):
        for b in (-PHI, PHI):
            v += [(0, a, b), (a, b, 0), (b, 0, a)]
    return unit(np.array(v))
def dodeca_verts:
    v = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    for a in (-1 / PHI, 1 / PHI):
        for b in (-PHI, PHI):
            v += [(0, a, b), (a, b, 0), (b, 0, a)]
    return unit(np.array(v))
def ico_faces(V):
    d = V @ V.T; e = np.sort(d[d < 0.999])[-1]
    F = []
    for i, j, k in itertools.combinations(range(12), 3):
        if abs(d[i, j] - e) < 1e-6 and abs(d[j, k] - e) < 1e-6 and abs(d[i, k] - e) < 1e-6: F.append((i, j, k))
    return F
def geodesic(freq):
    V = ico_verts; pts = []
    for i, j, k in ico_faces(V):
        for a in range(freq + 1):
            for b in range(freq + 1 - a):
                cc = freq - a - b
                pts.append((a * V[i] + b * V[j] + cc * V[k]) / freq)
    P = unit(np.array(pts)); keep = []
    for p in P:
        if not any(np.dot(p, q) > 1 - 1e-9 for q in keep): keep.append(p)
    return np.array(keep)
def ring(n, tilt_deg, az0_deg, down=False):
    t = math.radians(tilt_deg); out = []
    for k in range(n):
        az = math.radians(az0_deg + k * 360.0 / n)
        z = -math.cos(t) if down else math.cos(t)
        out.append((math.sin(t) * math.cos(az), math.sin(t) * math.sin(az), z))
    return np.array(out)
def hex_antiprism_normals:
    Rr = 1.0; h = math.sqrt(1 - ((1 - math.cos(math.pi / 6)) ** 2 + math.sin(math.pi / 6) ** 2))
    top = [np.array([math.cos(k * math.pi / 3), math.sin(k * math.pi / 3), h / 2]) for k in range(6)]
    bot = [np.array([math.cos(k * math.pi / 3 + math.pi / 6), math.sin(k * math.pi / 3 + math.pi / 6), -h / 2]) for k in range(6)]
    N = [np.array([0, 0, 1.0]), np.array([0, 0, -1.0])]
    for k in range(6):
        for tri in [(top[k], top[(k + 1) % 6], bot[k]), (bot[k], bot[(k + 1) % 6], top[(k + 1) % 6])]:
            n = np.cross(tri[1] - tri[0], tri[2] - tri[0]); cen = sum(tri) / 3
            if np.dot(n, cen) < 0: n = -n
            N.append(n)
    return unit(np.array(N)), h
cube_n = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.0]])
hexprism_n = np.vstack([[[0, 0, 1.0], [0, 0, -1.0]], ring(6, 90, 0)])
hexanti_n, hexanti_h = hex_antiprism_normals
dodeca_n = ico_verts
icosa_n = dodeca_verts
geo32_n = unit(np.vstack([ico_verts, dodeca_verts]))
geo42_n = geodesic(2); geo92_n = geodesic(3)
# brilliant cut, standard proportions: crown 34.5 deg, pavilion 40.75 deg [PUBLISHED Tolkowsky-type ideal angles];
# star 21.7 deg, upper girdle 41.6 deg, lower girdle 42.0 deg [ASSUMED typical facet angles]
BR = dict(crown=34.5, pavilion=40.75, star=21.7, upper_girdle=41.6, lower_girdle=42.0)
brill57_n = np.vstack([[[0, 0, 1.0]], ring(8, BR['star'], 22.5), ring(8, BR['crown'], 0), ring(16, BR['upper_girdle'], 11.25),
                       ring(8, BR['pavilion'], 0, down=True), ring(16, BR['lower_girdle'], 11.25, down=True)])
brill17_n = np.vstack([[[0, 0, 1.0]], ring(8, BR['crown'], 0), ring(8, BR['pavilion'], 0, down=True)])
tess_mid_n = unit(np.array([v for v in itertools.permutations([1, 1, 0]) ] + [(1, -1, 0), (-1, 1, 0), (-1, -1, 0), (1, 0, -1), (-1, 0, 1), (-1, 0, -1), (0, 1, -1), (0, -1, 1), (0, -1, -1)], float))
tess_mid_n = np.unique(np.round(tess_mid_n, 9), axis=0)

rngG = np.random.default_rng(385062)
DIRS = unit(rngG.normal(size=(20000, 3)))           # far-field test directions
DIRS_V = unit(rngG.normal(size=(120000, 3)))        # for cell sizes
SHELL_R = 0.05        # ASSUMED shell circumradius, same for every geometry
OVERLAP = 1.3         # ASSUMED lens half-angle = 1.3 x own cell radius (gives stereo overlap)
H_CAP = 60.0          # ASSUMED widest lens half-angle (120 deg lens)
SUBPX = 0.1           # ASSUMED disparity / centroid precision in pixels (same as prior run)
def cell_half_angles(N):
    d = DIRS_V @ N.T; nearest = d.argmax(1); ang = np.degrees(np.arccos(np.clip(d.max(1), -1, 1)))
    return np.array([ang[nearest == j].max if np.any(nearest == j) else 0.0 for j in range(len(N))])
def layer(N, r, scale=1.0, name=''):
    h = np.minimum(OVERLAP * cell_half_angles(N) * scale, H_CAP)
    return dict(n=N, r=np.full(len(N), r), h=h, name=name)
def merge(*Ls):
    return dict(n=np.vstack([L['n'] for L in Ls]), r=np.concatenate([L['r'] for L in Ls]), h=np.concatenate([L['h'] for L in Ls]))
APEX = dict(n=np.array([[0, 0, -1.0]]), r=np.array([SHELL_R]), h=np.array([2.5]))   # ASSUMED 5 deg full-angle telephoto at the cone apex
GEOMS = {
  'G1 cube (6)': merge(layer(cube_n, SHELL_R)),
  'G2a hex prism (8)': merge(layer(hexprism_n, SHELL_R)),
  'G2b hex antiprism (14)': merge(layer(hexanti_n, SHELL_R)),
  'G3a brilliant single-cut 17 + cone apex (18)': merge(layer(brill17_n, SHELL_R), APEX),
  'G3b brilliant full-cut 57 + cone apex (58)': merge(layer(brill57_n, SHELL_R), APEX),
  'G3c brilliant full-cut 57 + cone apex (58) x 4 time slices': merge(layer(brill57_n, SHELL_R), APEX),
  'G4 dodecahedron (12)': merge(layer(dodeca_n, SHELL_R)),
  'G5 icosahedron (20)': merge(layer(icosa_n, SHELL_R)),
  'G6a geodesic (32)': merge(layer(geo32_n, SHELL_R)),
  'G6b geodesic (42)': merge(layer(geo42_n, SHELL_R)),
  'G6c geodesic (92)': merge(layer(geo92_n, SHELL_R)),
  'G7a 4D tesseract-projected 6+12+6 (24) x 4 time slices': merge(layer(cube_n, SHELL_R), layer(tess_mid_n, 0.75 * SHELL_R), layer(cube_n, 0.5 * SHELL_R, 0.5)),
  'G7b 4D nested geodesic 92 + icosa 20 inner (112) x 4 time slices': merge(layer(geo92_n, SHELL_R), layer(icosa_n, 0.5 * SHELL_R, 0.5)),
  'G8 hybrid: geodesic 42 context + brilliant 57 fine inner + cone apex (100) x 4 time slices': merge(layer(geo42_n, SHELL_R), layer(brill57_n, 0.6 * SHELL_R, 0.5), APEX),
}
TIME_SLICES = {k: (4 if 'time slices' in k else 1) for k in GEOMS}
def score_geom(G, Z_list=(1.0, 5.0), tilt_deg=0.0):
    n, r, h = G['n'], G['r'], G['h'] + tilt_deg
    P = n * r[:, None]
    cosang = DIRS @ n.T
    vis = cosang >= np.cos(np.radians(h))[None, :]
    nv = vis.sum(1)
    res_rad = 2 * np.radians(np.minimum(h, 89.0)) / PX_W          # rad per pixel, same pixel count per face (ASSUMED)
    sig_th = SUBPX * res_rad
    out = dict(faces=int(len(n)), sphere_seen_share=g((nv >= 1).mean), blind_share=g((nv == 0).mean),
               stereo_share_2plus_views=g((nv >= 2).mean), mean_views_per_direction=g(nv.mean),
               finest_res_mrad_per_px=g(res_rad.min * 1e3), coarsest_res_mrad_per_px=g(res_rad.max * 1e3),
               multiscale_dynamic_range_x=g(res_rad.max / res_rad.min))
    ia, ib = np.triu_indices(len(n), 1)
    D = P[ia] - P[ib]; D2 = (D ** 2).sum(1); sp = np.maximum(sig_th[ia], sig_th[ib])
    best = np.full(len(DIRS), np.inf)
    for s in range(0, len(DIRS), 1000):
        u = DIRS[s:s + 1000]; V = vis[s:s + 1000]
        both = V[:, ia] & V[:, ib]
        Bp = np.sqrt(np.maximum(D2[None, :] - (u @ D.T) ** 2, 1e-30))
        q = np.where(both, sp[None, :] / Bp, np.inf)
        best[s:s + 1000] = q.min(1)
    ok_ = np.isfinite(best)
    comb = best[ok_] / np.sqrt(np.maximum(nv[ok_] - 1, 1))
    for Z in Z_list:
        out[f'depth_sigma_m_at_{Z:g}m_median'] = g(np.median(Z * Z * comb)) if ok_.any else None
        out[f'depth_sigma_m_at_{Z:g}m_p90'] = g(np.percentile(Z * Z * comb, 90)) if ok_.any else None
    out['stacked_layer_gain_x_sqrt_mean_views'] = g(math.sqrt(max(nv.mean, 1e-12)))
    out['always_on_periph_power_mW'] = g(len(n) * P_PERIPH_mW)
    out['pixel_load_relative_to_cube'] = g(len(n) / 6.0)
    return out
geo = {}
for k, G in GEOMS.items:
    s = score_geom(G); T = TIME_SLICES[k]; s['time_slices'] = T
    if T > 1:
        # 4D: velocity sigma from linear fit over T slices at 100 fps (ASSUMED) DERIVED sigma_v = sigma_Z sqrt(12/(T(T^2-1)))/dt
        dt = 0.01
        s['velocity_sigma_m_per_s_at_1m'] = g(s['depth_sigma_m_at_1m_median'] * math.sqrt(12 / (T * (T * T - 1))) / dt)
        s['velocity_sigma_m_per_s_at_5m'] = g(s['depth_sigma_m_at_5m_median'] * math.sqrt(12 / (T * (T * T - 1))) / dt)
    else:
        s['velocity_sigma_m_per_s_at_1m'] = g(s['depth_sigma_m_at_1m_median'] * math.sqrt(2) / 0.01)
        s['velocity_sigma_m_per_s_at_5m'] = g(s['depth_sigma_m_at_5m_median'] * math.sqrt(2) / 0.01)
    s['compound_eye_interfacet_angle_deg_DERIVED_sqrt(4pi/n)'] = g(math.degrees(math.sqrt(4 * math.pi / s['faces'])))
    geo[k] = s
# composite score: min-max normalize, weights ASSUMED
W = dict(sphere_seen_share=(0.15, +1), stereo_share_2plus_views=(0.15, +1), multiscale_dynamic_range_x=(0.10, +1),
         depth_sigma_m_at_1m_median=(0.10, -1), depth_sigma_m_at_5m_median=(0.10, -1), stacked_layer_gain_x_sqrt_mean_views=(0.10, +1),
         velocity_sigma_m_per_s_at_5m=(0.10, -1), always_on_periph_power_mW=(0.20, -1))
def composite(tab, weights, logk=):
    keys = list(tab); sc = {k: 0.0 for k in keys}
    for m, (w, sgn) in weights.items:
        v = np.array([tab[k][m] for k in keys], float)
        if m in logk: v = np.log(v)
        lo, hi = v.min, v.max; z = np.zeros_like(v) if hi == lo else (v - lo) / (hi - lo)
        if sgn < 0: z = 1 - z
        for k, zz in zip(keys, z): sc[k] += w * zz
    return {k: g(v) for k, v in sorted(sc.items, key=lambda kv: -kv[1])}
LOGK = ('multiscale_dynamic_range_x', 'depth_sigma_m_at_1m_median', 'depth_sigma_m_at_5m_median', 'velocity_sigma_m_per_s_at_5m', 'always_on_periph_power_mW')
comp = composite(geo, W, LOGK)
W_nopower = {k: v for k, v in W.items if k != 'always_on_periph_power_mW'}
comp_np = composite(geo, W_nopower, LOGK)
OUT['M1_shell_geometry_sweep_MODELED'] = dict(
    assumptions_ASSUMED=dict(shell_radius_m=SHELL_R, lens_half_angle_rule='1.3 x own cell radius, capped at 60 deg', pixels_per_face=f'{PX_W} across (PUBLISHED IMX636 width)',
        subpixel_precision_px=SUBPX, inner_layers='half the half-angle of their own cells (fine scale)', cone_apex_telephoto_half_angle_deg=2.5,
        brilliant_angles_deg=BR, time_slice_rate_fps=100, test_directions=len(DIRS)),
    per_geometry=geo, composite_score_with_power_weight_0p20=comp, composite_score_without_power=comp_np,
    weights_ASSUMED={k: v[0] for k, v in W.items})

# ====================== M2 cone wave horn + optical pinpointer ======================
def piston_directivity(ka):
    # baffled circular piston, DERIVED textbook: D = (ka)^2 / (1 - J1(2ka)/ka)
    return ka * ka / (1 - j1(2 * ka) / ka)
def piston_hpbw_deg(ka):
    return 180.0 if ka <= 1.616 else 2 * math.degrees(math.asin(1.616 / ka))
EAP = 0.5   # ASSUMED conical horn aperture efficiency
horn = {}
cases = [('ultrasonic air 40 kHz', 343.0, 40e3, 0.010), ('ultrasonic air 175 kHz', 343.0, 175e3, 0.0035),
         ('sonar water 200 kHz', 1481.0, 200e3, 0.010), ('radar 62 GHz (mid of PUBLISHED IWR6843 60-64 GHz)', c_light, 62e9, None)]
for lab, cs, f, d0 in cases:
    lam = cs / f
    if d0 is None:
        D_flat = 10 ** (5.0 / 10); hp_flat = 80.0; flat_note = 'patch element 5 dBi, 80 deg beam (ASSUMED)'
    else:
        ka0 = math.pi * d0 / lam; D_flat = piston_directivity(ka0); hp_flat = piston_hpbw_deg(ka0); flat_note = f'bare transducer face {d0*1e3:g} mm (ASSUMED)'
    row = dict(wavelength_m=g(lam), flat_face=flat_note, flat_directivity_dBi=g(10 * math.log10(D_flat)), flat_hpbw_deg=g(hp_flat))
    for Dh in [0.02, 0.04, 0.06]:
        kah = math.pi * Dh / lam
        D_h = EAP * kah * kah
        gdb = 10 * math.log10(D_h / D_flat)
        row[f'horn mouth {Dh*1e3:g} mm'] = dict(horn_directivity_dBi=g(10 * math.log10(D_h)), gain_over_flat_dB=g(gdb),
            hpbw_deg=g(piston_hpbw_deg(kah)), beam_narrowing_x=g(hp_flat / piston_hpbw_deg(kah)),
            two_way_echo_snr_gain_dB=g(2 * gdb), range_gain_x_two_way_r4=g(10 ** (2 * gdb / 40)),
            angle_accuracy_gain_x=g((hp_flat / piston_hpbw_deg(kah)) * 10 ** (2 * gdb / 20)))
    horn[lab] = row
opt = {}
wide_h = 60.0
for th in [1.0, 2.5, 5.0]:
    res = 2 * math.radians(th) / PX_W
    need_D = 1.22 * 550e-9 / res
    opt[f'apex telephoto half-angle {th:g} deg'] = dict(zoom_vs_60deg_face_x=g(wide_h / th), res_mrad_per_px=g(res * 1e3),
        pointing_precision_mrad_at_0p1px=g(res * 0.1e3), aperture_needed_for_diffraction_match_mm_550nm=g(need_D * 1e3))
OUT['M2_cone_wave_horn_and_pinpoint_MODELED'] = dict(assumptions_ASSUMED=dict(horn_aperture_efficiency=EAP, sound_speed_air_m_s=343.0, sound_speed_water_m_s=1481.0,
    note='horn treated as a uniform piston of the mouth size times efficiency; two-way gain counts transmit and receive through the same horn'),
    wave_horn=horn, optical_pinpointer=opt,
    diffraction_reference_DERIVED_from_his_E2='1.22 lambda / D at 550 nm: 0.671 / 0.224 / 0.067 mrad for D 1 / 3 / 10 mm')

# ====================== M3 inner eye, flipped sight, eye anatomy ======================
SCREEN_R = SHELL_R * 0.9; EYE_RAD = 0.004; STALK_RAD = 0.0015; RI = 0.012   # ASSUMED
INNER_PX = 2 * 3840 * 2160      # ASSUMED dual-fisheye 4K per inner eye
def inner_positions(N):
    if N == 1: return np.zeros((1, 3)), np.array([[0, 0, -1.0]])
    if N == 2: Q = np.array([[0, 0, 1.0], [0, 0, -1.0]])
    elif N == 3: Q = ring(3, 90, 0)
    elif N == 4: Q = unit(np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1.0]]))
    elif N == 6: Q = cube_n.copy
    return Q * RI, unit(Q)
SP = unit(np.random.default_rng(7).normal(size=(20000, 3))) * SCREEN_R
def seg_hits(a, Pts, c, rad):
    d = Pts - a; L2 = (d * d).sum(1); t = np.clip(((c - a) @ d.T) / L2, 0, 1)
    closest = a + t[:, None] * d
    return ((closest - c) ** 2).sum(1) < rad * rad
inner = {}
LAYER_GAP = 0.005    # ASSUMED spacing of stacked inner screen layers
for N in [1, 2, 3, 4, 6]:
    Q, S = inner_positions(N)
    occ = []
    for j in range(N):
        bodies = [(Q[j], EYE_RAD, j)]
        L = np.linalg.norm(Q[j]) if N > 1 else 0.0
        for t in np.linspace(EYE_RAD + STALK_RAD, SCREEN_R - L, 12):
            bodies.append((Q[j] + S[j] * t, STALK_RAD, -1 - j))
        occ += bodies
    seen = np.zeros((N, len(SP)), bool)
    for j in range(N):
        blocked = np.zeros(len(SP), bool)
        for c, rad, owner in occ:
            if owner == j: continue
            blocked |= seg_hits(Q[j], SP, c, rad)
        seen[j] = ~blocked
    cnt = seen.sum(0)
    single_fail = min(((cnt - seen[j]) >= 1).mean for j in range(N)) if N > 1 else 0.0
    sig_th = SUBPX * math.pi / 3840
    if N > 1:
        best = np.full(len(SP), np.inf)
        for a, b in itertools.combinations(range(N), 2):
            both = seen[a] & seen[b]; u = unit(SP); D = Q[a] - Q[b]
            Bp = np.sqrt(np.maximum((D @ D) - (u @ D) ** 2, 1e-30))
            best = np.where(both, np.minimum(best, sig_th / Bp), best)
        fin = np.isfinite(best)
        layer_sig = float(np.median(SCREEN_R ** 2 * best[fin])) if fin.any else float('inf')
        stereo_share = fin.mean
    else:
        layer_sig = float('inf'); stereo_share = 0.0
    lat_phys = 1000 / 240 + 1000 / 240 + 0.3 * (N - 1)
    lat_virt = 0.3 * (N - 1)
    outer_px = GEOMS[next(iter(comp))]['n'].shape[0] * PX_W * PX_H
    inner[f'N {N}'] = dict(screen_seen_share=g((cnt >= 1).mean), redundant_2plus_share=g((cnt >= 2).mean),
        seen_share_after_worst_single_eye_failure=g(single_fail), stereo_share=g(stereo_share),
        layer_depth_sigma_m_at_screen=(g(layer_sig) if math.isfinite(layer_sig) else None),
        layer_separation_margin_x=(g(LAYER_GAP / layer_sig) if math.isfinite(layer_sig) else 0.0),
        pixel_preservation_vs_winning_outer_shell=g(min(1.0, N * INNER_PX / outer_px)),
        latency_ms_physical_screens=g(lat_phys), latency_ms_virtual_inner_eye=g(lat_virt), power_mW=g(N * 500.0))
Wi = dict(screen_seen_share=(0.2, +1), redundant_2plus_share=(0.15, +1), seen_share_after_worst_single_eye_failure=(0.2, +1),
          layer_separation_margin_x=(0.15, +1), pixel_preservation_vs_winning_outer_shell=(0.1, +1), latency_ms_physical_screens=(0.1, -1), power_mW=(0.1, -1))
comp_i = composite(inner, Wi)
anat = dict(
  source='bait-step4-/RESULTS-.md, section  add-on (eyes of all kinds), and EYES-.json; the 054 anatomy packet (packet-B2-anatomy-sensing, JX-PPA-054 proposed) covers ears, mouths, nose and fingers and only points to the eye-like sensing of PPA-17 (64/206,028), so its eye features were taken from the  list',
  features_used=['camera-type eyes (lens and focus)', 'compound (insect) arrays for wide view with no moving parts', 'mantis-shrimp polarization and multi-band channels (the prisms and polarity flaps)',
                 'cat-tapetum back reflector for double-pass absorption', 'pit-viper IR pits for hot-spot watch', 'eagle-fovea dense centers', 'iris and pupil apertures (the latches)',
                 'layered retina-type detector stacks', 'blink and tears: latch eyelid wiper plus breathable-skin fluid film'],
  fovea_pixel_share_MODELED=g(0.10 + 0.90 / 16), fovea_compute_saving_x_MODELED=g(1 / (0.10 + 0.90 / 16)),
  fovea_assumption_ASSUMED='10 percent of field at full density, rest at 1/4 linear density',
  iris_light_range_x_DERIVED_D2={f'D x{k}': k * k for k in (1, 2, 4)}, iris_range_dB_DERIVED=g(10 * math.log10(16)),
  tapetum_double_pass_DERIVED={f'single a {a}': dict(absorbed=g(1 - (1 - a) ** 2), shot_snr_gain_x=g(math.sqrt((1 - (1 - a) ** 2) / a))) for a in (0.3, 0.5, 0.7)},
  mantis_channels_MODELED=dict(rgb_only=3, rgb_x_4_polarization=12, light_per_polarization_channel_share_ASSUMED=0.25),
  layered_retina_stack_layers_ASSUMED=3, pit_viper_ir='OPEN in the notes, no number used', blink_tear_cleaning='OPEN in the notes, no number used',
  flipped_sight_cost_DERIVED='index remap only, 0 arithmetic operations per pixel, 0 ms added')
OUT['M3_inner_eye_MODELED'] = dict(assumptions_ASSUMED=dict(screen_radius_m=g(SCREEN_R), inner_eye_body_radius_m=EYE_RAD, stalk_radius_m=STALK_RAD, inner_ring_radius_m=RI,
    inner_eye_pixels=INNER_PX, screen_refresh_hz=240, inner_capture_fps=240, fusion_ms_per_extra_eye=0.3, inner_eye_power_mW=500, layer_gap_m=LAYER_GAP),
    per_count=inner, composite_score=comp_i, eye_anatomy_fold_in=anat)

# ====================== M4 shakers and tilting ======================
def sr_gain(k, fill):
    # interleaved sampling raises Nyquist by k; pixel box MTF sinc(pi F p f) hits 0.1 at f p = 0.907871/F (DERIVED)
    lim = 2 * 0.907871 / fill
    return min(k, lim), lim
sr = {}
for fill in [1.0, 0.7, 0.5]:
    for k in [2, 3, 4]:
        gl, lim = sr_gain(k, fill)
        sr[f'fill {fill}, {k}x{k} dither grid'] = dict(linear_resolution_gain_x=g(gl), mtf10_limit_x=g(lim), pixel_count_equiv_gain_x=g(gl * gl), frames_per_superframe=k * k)
dyn = {}
f_rad = PX_W / (2 * math.radians(60))
for lever in [0.01, 0.05]:
    for th in [2.0, 5.0, 10.0]:
        B = 2 * lever * math.sin(math.radians(th))
        s1 = 1.0 * SUBPX / f_rad / B; s5 = 25.0 * SUBPX / f_rad / B
        dyn[f'lever {lever} m, tilt +/-{th:g} deg'] = dict(dynamic_baseline_m=g(B), mono_face_depth_sigma_1m=g(s1), mono_face_depth_sigma_5m=g(s5))
# static-edge refresh for event pixels: edge log-contrast exponential, mean 0.5 (ASSUMED); threshold C (ASSUMED)
stat = {}
for C in [0.15, 0.2, 0.3]:
    for A in [0.25, 0.5, 1.0]:
        stat[f'threshold {C}, dither {A} px'] = dict(static_edges_refreshed_share=g(math.exp(-C / (0.5 * min(1.0, A)))), without_dither=0.0)
blur = {}
for w_shake in [0.2, 0.5, 1.0]:
    for texp in [0.002, 0.01]:
        b0 = w_shake * texp * f_rad
        blur[f'shake {w_shake} rad/s, exposure {texp*1e3:g} ms'] = dict(blur_px_no_tilt=g(b0), blur_px_with_tilt_stabilization_20dB=g(b0 / 10))
pw = {}
for Cp in [0.1e-6, 0.5e-6]:
    for Vp in [10.0, 20.0]:
        for fd in [30.0, 100.0]:
            per_axis = Cp * Vp * Vp * fd * 0.5 * 1e3   # 0.5 energy recovery ASSUMED
            per_face = 2 * per_axis
            pw[f'C {Cp*1e6:g} uF, {Vp:g} V, {fd:g} Hz'] = dict(per_face_mW=g(per_face), hybrid_100_faces_all_on_mW=g(100 * per_face), hybrid_100_faces_duty_0p1_mW=g(10 * per_face))
cube_tilt = {gk: {f'tilt {t:g} deg': dict(stereo_share=score_geom(GEOMS[gk], tilt_deg=t)['stereo_share_2plus_views'], depth_sigma_5m_median=score_geom(GEOMS[gk], tilt_deg=t)['depth_sigma_m_at_5m_median']) for t in [0.0, 5.0, 10.0, 15.0]} for gk in ['G1 cube (6)', 'G6c geodesic (92)']}
OUT['M4_shakers_and_tilt_MODELED'] = dict(super_resolution=sr, dynamic_parallax=dyn, static_edge_refresh=stat, motion_blur=blur, actuator_power=pw,
    stereo_overlap_vs_active_tilt_sweep=cube_tilt, note='super-resolution assumes a static scene over k*k sub-frames and optics sharper than the pixel; diffraction can cap it first')

# ====================== M5 chained fallback + quiet tuner ======================
rng = np.random.default_rng(20261211)   # same seed and draw order as prior run
def scene(n, mean, rho=0.97, sd=0.015):
    a = np.empty(n); a[0] = mean
    e = rng.normal(0, sd, n)
    for i in range(1, n): a[i] = mean + rho * (a[i - 1] - mean) + e[i]
    return np.clip(a, 0, 1)
def gate_share(a):
    return np.where(a < 0.2, 0.046667 + a, 0.046667 + 5.0 * a)
def run_fallback(a, thr, hyst, det, keyframe=1.0):
    mode = 0; cost = 0.0; sw = 0; s = gate_share(a)
    for i in range(len(a)):
        if mode == 0 and a[i] > thr + hyst: mode = 1; sw += 1; cost += keyframe
        elif mode == 1 and a[i] < thr - hyst: mode = 0; sw += 1; cost += keyframe
        cost += (1.0 + det) if mode == 1 else s[i]
    return cost / len(a), sw / (len(a) / 3600.0)
C_MICRO = 16 * 9 / (PX_W * PX_H); C_MED = 160 * 90 / (PX_W * PX_H)   # DERIVED pixel ratios
def run_chain(a, r_floor, k_sw, fixed_poll, thr=0.2, hyst=0.02, r_max=100.0, q_thr=0.08, trip=0.02):
    mode = 0; cost = 0.0; sw = 0; r = r_max; calm = 0; worst = 0.0
    for i in range(len(a)):
        ai = a[i]
        if ai < q_thr:
            calm += 1
            if calm >= 3: r = max(r_floor, r / 2)
        else:
            calm = 0; r = r_max
        cost += r * (C_MICRO + fixed_poll)
        if mode == 0 and ai > thr + hyst: mode = 1; sw += 1; cost += k_sw
        elif mode == 1 and ai < thr - hyst: mode = 0; sw += 1; cost += k_sw
        if mode == 1: cost += 1.0
        else:
            if ai > trip: cost += C_MED
            cost += ai
    return cost / len(a), sw / (len(a) / 3600.0)
n = 3600 * 50
SC = {}
for mean in [0.05, 0.2, 0.3, 0.4]: SC[mean] = scene(n, mean)
ch = {}
for mean, a in SC.items:
    go = float(gate_share(a).mean); sf, sfs = run_fallback(a, 0.2, 0.02, 0.01)
    row = dict(gate_only_share=g(go), single_fallback_share=g(sf), single_fallback_overhead_vs_gate=g(sf - go))
    for rf in [10.0, 25.0, 50.0]:
        for ksw in [0.0, 0.25, 1.0]:
            for fp in [0.0, 0.0005]:
                cs, sph = run_chain(a, rf, ksw, fp)
                row[f'chain floor {rf:g} fps, switch {ksw}, fixed poll {fp}'] = dict(share=g(cs), overhead_vs_gate_only=g(cs - go), vs_single_fallback=g(cs - sf),
                    switches_per_hour=g(sph), worst_wake_ms=g(1000 / rf + 2.0), wake_ms_when_active=g(1000 / 100 + 2.0))
    ch[f'mean activity {mean}'] = row
OUT['M5_chained_fallback_quiet_tuner_MODELED'] = dict(assumptions_ASSUMED=dict(micro_gate='16x9 thumbnail, cost DERIVED 0.00015625 frame', medium_gate='160x90, cost DERIVED 0.015625 frame',
    max_poll_fps=100, tuner='halve poll rate after 3 calm seconds (activity under 0.08), jump to 100 fps on any trip', medium_gate_latency_ms=2.0, hysteresis=0.02, threshold=0.2,
    always_busy_cap_DERIVED=g(1 + 100 * C_MICRO)), per_activity=ch,
    reproduced_prior_quiet=dict(gate_only=ch['mean activity 0.05']['gate_only_share'], single_fallback=ch['mean activity 0.05']['single_fallback_share']))

# ====================== M6 Vision Brain false-memory stress test ======================
T, K = 100000, 32
rs = np.random.default_rng(6203)
bgA = rs.normal(0, 3, K); bgB = rs.normal(0, 3, K)
state = np.zeros(T, np.int8); light = np.zeros(T); wt = rs.uniform(0.7, 1.3, K)
t = 0; s_ = 0; switches = []
while t < T:
    L = int(rs.geometric(1 / 3000)); state[t:t + L] = s_; t += L; s_ ^= 1
    if t < T: switches.append(t)
lev = 0.0; t = int(rs.geometric(1 / 4000)); light_ev = []
while t < T:
    new = lev + rs.choice([-1, 1]) * rs.uniform(2, 5)
    ramp = 1 if rs.random < 0.5 else 20
    light[t:t + ramp] = np.linspace(lev, new, ramp + 1)[1:]; light[t + ramp:] = new
    light_ev.append(t); lev = new; t += max(ramp, int(rs.geometric(1 / 4000)))
obj = np.zeros((T, K), np.float32); events = []
def add_event(kind, t0):
    dur = int(rs.integers(5, 61)) if kind != 'occlusion' else int(rs.integers(3, 31))
    nt = int(rs.integers(1, 5)) if kind != 'occlusion' else int(rs.integers(4, 13))
    k0 = int(rs.integers(0, K)); tiles = [(k0 + i) % K for i in range(nt)]
    t1 = min(T, t0 + dur)
    sgn = rs.choice([-1, 1])
    if kind == 'strong': prof = np.full(t1 - t0, rs.uniform(3, 8))
    elif kind == 'subtle': prof = np.full(t1 - t0, rs.uniform(1.0, 2.5))
    elif kind == 'occlusion': prof = np.full(t1 - t0, rs.uniform(2, 6))
    else:
        rate = rs.uniform(0.02, 0.08); top = rs.uniform(1.5, 4); prof = np.minimum(top, rate * np.arange(1, t1 - t0 + 1))
    if kind == 'adversarial_moving':
        step = int(rs.integers(3, 8))
        for i, tt in enumerate(range(t0, t1)):
            sh = i // step
            for k in tiles: obj[tt, (k + sh) % K] += sgn * prof[i]
    else:
        for k in tiles: obj[t0:t1, k] += sgn * prof
    events.append((kind, t0, t1, tiles))
for t0 in np.nonzero(rs.random(T) < 0.01)[0]:
    u = rs.random; add_event('strong' if u < 0.4 else ('subtle' if u < 0.7 else 'adversarial_moving'), int(t0))
for t0 in np.nonzero(rs.random(T) < 0.003)[0]: add_event('occlusion', int(t0))
truth = obj != 0
semb = np.where(state[:, None] == 0, bgA[None, :], bgB[None, :])
SEM = (semb + obj).astype(np.float32)        # meaning of the tile (no light, no noise)
DELTA = 0.5                                  # ASSUMED smallest change that matters, in noise sigma
base = semb + light[:, None] * wt[None, :]
X = (base + obj).astype(np.float32)
RHO = 0.3; NOISE = 1.0; C_OBS = 0.005
BASECFG = dict(raw=dict(obs=[0], alpha=[0.05], norm=False, protos=False, rule='single'),
           triad=dict(obs=[0, 1, 2], alpha=[0.05] * 3, norm=True, protos=False, rule='majority'),
           dual=dict(obs=[0, 1, 2, 3, 4, 5], alpha=[0.05] * 3 + [0.0] * 3, norm=True, protos=True, rule='and_majority'),
           dual_pooled=dict(obs=[0, 1, 2, 3, 4, 5], alpha=[0.05] * 3 + [0.0] * 3, norm=True, protos=True, rule='and_pooled'))
TAUS = [1.0, 1.5, 2.0]
K3 = math.sqrt(RHO + (1 - RHO) / 3)   # DERIVED noise of a 3-observer mean relative to one observer
CFG = {f'{nm} tau {tu}': dict(cf, tau=tu, base=nm) for nm, cf in BASECFG.items for tu in TAUS}
def decide(rule, res, tau):
    if rule == 'single': return np.abs(res[0]) < tau
    if rule == 'majority': return (np.abs(res) < tau).sum(0) >= 2
    if rule == 'and_majority': v = np.abs(res) < tau; return (v[:3].sum(0) >= 2) & (v[3:].sum(0) >= 2)
    return (np.abs(res[:3].mean(0)) < tau * K3) & (np.abs(res[3:].mean(0)) < tau * K3)
st = {}
for name, cf in CFG.items:
    no = len(cf['obs'])
    st[name] = dict(b=np.repeat(X[0][None, :], no, 0).astype(np.float64), lib=[], rec=np.zeros((T, K), bool), stale=np.zeros((T, K), bool),
                    sem=SEM[0].astype(np.float64).copy, stable=np.zeros(K), recalls=0, lib_pushes=0)
nr = np.random.default_rng(99)
CH = 2000
for c0 in range(0, T, CH):
    shared = nr.normal(size=(CH, K)); indiv = nr.normal(size=(CH, 6, K))
    for i in range(CH):
        tt = c0 + i
        if tt >= T: break
        xs = X[tt][None, :] + NOISE * (math.sqrt(RHO) * shared[i][None, :] + math.sqrt(1 - RHO) * indiv[i])
        for name, cf in CFG.items:
            S = st[name]; o = cf['obs']; x = xs[o]; b = S['b']
            S['stale'][tt] = np.abs(SEM[tt] - S['sem']) > DELTA
            res = x - b
            if cf['norm']: res = res - np.median(res, axis=1, keepdims=True)
            cached = decide(cf['rule'], res, cf['tau'])
            via = np.full(K, -1)
            scene_change = (~cached).mean >= 0.5
            if cf['protos'] and scene_change and S['lib']:
                for j, (P, Psem) in enumerate(S['lib']):
                    rp = x - P; rp = rp - np.median(rp, axis=1, keepdims=True)
                    cj = decide(cf['rule'], rp, 0.75 * cf['tau']) & ~cached & (via < 0)
                    via = np.where(cj, j, via)
                cached = cached | (via >= 0)
            rec = ~cached
            S['rec'][tt] = rec
            if cf['protos'] and scene_change and np.median(S['stable']) > 20:
                S['lib'] = ([(b.copy, S['sem'].copy)] + S['lib'])[:2]; S['lib_pushes'] += 1
            for j, (P, Psem) in enumerate(S['lib']):
                m = via == j
                if m.any: S['sem'][m] = Psem[m]; S['recalls'] += int(m.sum)
            al = np.array(cf['alpha'])[:, None]
            rk = rec | (via >= 0)
            b[:] = np.where(rk[None, :], x, b + al * (x - b))
            S['sem'] = np.where(rec, SEM[tt], S['sem'])
            S['stable'] = np.where(rec, 0, S['stable'] + 1)
def brain_metrics(name):
    S = st[name]; rec = S['rec']; stale = S['stale']; n_obs = len(CFG[name]['obs'])
    fm = (~rec & stale).sum / max(1, stale.sum)
    by = {}; kinds = ['strong', 'subtle', 'adversarial_moving', 'occlusion']
    for kind in kinds:
        msk = np.zeros((T, K), bool)
        for kd, t0, t1, tiles in events:
            if kd == kind: msk[t0:t1, :] |= np.isin(np.arange(K), tiles) if kd != 'adversarial_moving' else True
        msk &= stale & truth
        by[kind] = g((~rec & msk).sum / max(1, msk.sum))
    sw_m = np.zeros((T, K), bool)
    for e in switches: sw_m[e:e + 60] = True
    sw_m &= stale & ~truth
    by['background_switch'] = g((~rec & sw_m).sum / max(1, sw_m.sum))
    missed = {k: [0, 0] for k in kinds}; lat = []
    for kd, t0, t1, tiles in events:
        cols = np.arange(K) if kd == 'adversarial_moving' else np.array(tiles)
        win = stale[t0:t1][:, cols] & truth[t0:t1][:, cols]
        if not win.any: continue
        missed[kd][1] += 1
        caught = rec[t0:t1][:, cols] & win
        hit = np.nonzero(caught.any(1))[0]
        if len(hit) == 0: missed[kd][0] += 1
        else: lat.append(int(hit[0] - np.nonzero(win.any(1))[0][0]))
    total_m = sum(v[0] for v in missed.values); total_e = sum(v[1] for v in missed.values)
    bgm = ~truth & ~stale
    hit_bg = ((~rec) & bgm).sum(1) / np.maximum(1, bgm.sum(1))
    quiet = np.ones(T, bool)
    for e in switches + light_ev: quiet[e:e + 60] = False
    steady = hit_bg[quiet].mean
    adapt = []
    for e in switches + light_ev:
        w = hit_bg[e:e + 500]
        idx = np.nonzero(w >= 0.9 * steady)[0]
        adapt.append(int(idx[0]) if len(idx) else 500)
    share = rec.mean + max(1, n_obs) * C_OBS
    prev_ok = np.vstack([np.ones((1, K), bool), (~stale[:-1]) | rec[:-1]])
    onset = stale & prev_ok
    onsets = int(onset.sum); caught_onset = int((onset & rec).sum)
    dwell = (stale & ~rec).sum / max(1, onsets)
    return dict(observers=n_obs, stale_tile_frames=int(stale.sum), false_memory_hit_rate=g(fm), false_memory_by_kind=by,
        missed_event_rate=g(total_m / max(1, total_e)), missed_by_kind={k: g(v[0] / max(1, v[1])) for k, v in missed.items}, events_scored=int(total_e),
        detection_delay_frames_median=g(np.median(lat)) if lat else None, detection_delay_frames_p95=g(np.percentile(lat, 95)) if lat else None,
        background_cache_hit_steady=g(steady), recompute_share=g(rec.mean), net_token_share=g(share), net_savings_x_vs_no_memory=g(1 / share),
        adaptation_frames_median=g(np.median(adapt)), adaptation_frames_p95=g(np.percentile(adapt, 95)),
        change_onsets=onsets, onset_false_memory_rate=g(1 - caught_onset / max(1, onsets)), false_memory_dwell_frames_per_onset=g(dwell),
        library_recall_tile_frames=int(S['recalls']), library_pushes=int(S['lib_pushes']))
brain_all = {k: brain_metrics(k) for k in CFG}
brain = {nm: brain_all[f'{nm} tau 2.0'] for nm in BASECFG}
def fm_at(nm, target, key):
    pts = sorted((brain_all[f'{nm} tau {tu}']['net_savings_x_vs_no_memory'], brain_all[f'{nm} tau {tu}'][key]) for tu in TAUS)
    xs_ = [math.log(p[0]) for p in pts]; ys_ = [p[1] for p in pts]
    lt = math.log(target)
    if lt < xs_[0] or lt > xs_[-1]: return None
    return g(float(np.interp(lt, xs_, ys_)))
matched = {f'savings {tg}x': {nm: dict(false_memory_hit_rate=fm_at(nm, tg, 'false_memory_hit_rate'), onset_false_memory_rate=fm_at(nm, tg, 'onset_false_memory_rate'),
            missed_event_rate=fm_at(nm, tg, 'missed_event_rate')) for nm in BASECFG} for tg in [1.5, 2.0, 3.0, 3.5]}
roc = {k: dict(false_memory_hit_rate=v['false_memory_hit_rate'], onset_false_memory_rate=v['onset_false_memory_rate'], missed_event_rate=v['missed_event_rate'],
               net_savings_x_vs_no_memory=v['net_savings_x_vs_no_memory']) for k, v in brain_all.items}
OUT['M6_vision_brain_false_memory_MODELED'] = dict(assumptions_ASSUMED=dict(frames=T, tiles_per_frame=K, noise_sigma=NOISE, observer_noise_correlation=RHO, 
    observer_cost_per_tile=C_OBS, smallest_change_that_matters_sigma=DELTA, false_memory_definition='tile reused from cache while its meaning (background state plus objects, no light, no noise) differs from the cached meaning by more than 0.5 sigma', events_per_frame=0.01, mix='40 percent strong 3-8 sigma, 30 percent subtle 1-2.5 sigma, 30 percent adversarial ramp-in moving 0.02-0.08 sigma per frame to 1.5-4 sigma',
    occlusions_per_frame=0.003, background_switch_mean_frames=3000, lighting_shift_mean_frames=4000, lighting_step_sigma='2 to 5, half abrupt, half 20-frame ramp',
    raw='1 log, alpha 0.05, no lighting normalization', triad='3 private logs alpha 0.05, lighting normalization, 2 of 3 vote',
    dual='triad A alpha 0.05 + triad B anchored private logs (alpha 0, keep the frame at last recompute), shared scene log of 2 past backgrounds recalled only on scene-change frames at 0.75 x threshold, both triads must vote cached (cross-check)',
    dual_pooled='same logs as dual, but each triad averages its 3 residuals (noise factor DERIVED sqrt(rho + (1 - rho)/3)) and both triad averages must pass', threshold_sweep_sigma=TAUS),
    counts=dict(events=len(events), background_switches=len(switches), lighting_shifts=len(light_ev), changed_tile_frames=int(truth.sum)),
    results_at_tau_2=brain, threshold_sweep=roc, matched_savings=matched, results_all=brain_all)

js = json.dumps(OUT, indent=1, sort_keys=True)
with open(os.path.join(R, 'vision_062_hard_run.json'), 'w') as fh: fh.write(js + '\n')
import hashlib; print('results sha256', hashlib.sha256((js + '\n').encode).hexdigest)
