#!/usr/bin/env python3
# 063 diodes, diamond cones and outward heat reuse run (public-safe paper model, Dec 11, 2026 PT).
# . Every number is a paper model that needs bench verification.
# Tags: PUBLISHED (outside source), DERIVED (closed-form physics), MODELED (this sim), ASSUMED (input picked here).
import json, math, cmath, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'results', 'sim_063_diodes_diamond_heat.json')

def g(x):
    return float('%.6g' % x)
def V(x, tag, note=None):
    d = {'value': g(x), 'tag': tag}
    if note:
        d['note'] = note
    return d
def dB(x):
    return -10.0 * math.log10(x)

h = 6.62607015e-34; c0 = 2.99792458e8; kB = 1.380649e-23  # PUBLISHED SI exact constants
LAM = 1550e-9; PSIG = 1e-3  # ASSUMED, same as Wave 1/2/3
NSIG = PSIG * LAM / (h * c0)
ISO = 181.99; THR = 158.923
G_OPEN = 0.14 ** 2; G_SMF = 0.14 ** 2 * (10.4e-6 / 1e-3) ** 2
R_PAINT = 0.05; R_CNT = 1 - 0.99965; R_TREE_CNT = 3.03171e-05
OUTJ = {'run': '063 optical diodes in canal locks, dual diamond cones, outward heat reuse', 'status': 'paper model only; nothing built or bench-tested'}

def total_dB(stray, iso=ISO):
    return dB(10 ** (-iso / 10.0) + stray)
def stray_w2(Rb, nb, Ag, tis, G):
    return 8 * tis * 0.5 * G * Rb ** nb * Ag
STRAY_BASE = stray_w2(R_PAINT, 2, 1.0, 1e-4, G_OPEN)
typ = total_dB(STRAY_BASE)
SMF_FACTOR = G_SMF / G_OPEN

# Kirchhoff floor (same formula as Wave 3)
def nocc(nu, T):
    return 1.0 / math.expm1(h * nu / (kB * T))
def glow(T, rx):
    nu = c0 / LAM; dnu = c0 * 0.8e-9 / LAM ** 2
    if rx == 'smf':
        n = 2 * nocc(nu, T) * dnu
    else:
        modes = 2 * (math.pi * (0.5e-3) ** 2 * math.pi * 0.14 ** 2) / LAM ** 2
        n = modes * nocc(nu, T) * dnu
    return n / NSIG

# ---------------- A. Wave-3 baselines reproduced ----------------
lk = 10 ** (-60 / 10) + 1e-6
A = dict(shared_box_dB=V(typ, 'MODELED'),
    mech_lock_K1_dB=V(total_dB(STRAY_BASE * lk), 'MODELED'), mech_lock_K2_dB=V(total_dB(STRAY_BASE * lk ** 2), 'MODELED'),
    mech_lock_K3_dB=V(total_dB(STRAY_BASE * lk ** 3), 'MODELED'),
    glow_300K_open_dB=V(dB(glow(300, 'open')), 'DERIVED'), glow_300K_smf_dB=V(dB(glow(300, 'smf')), 'DERIVED'))
OUTJ['A_baselines'] = A

# ---------------- B. optical diodes (Faraday isolators) as canal-lock light gates ----------------
# ASSUMED typical catalog-class figures for polarization-independent isolators near 1550 nm; need datasheets
ISOS = [('single_stage_38dB_IL0p5', 38.0, 0.5), ('dual_stage_55dB_IL0p8', 55.0, 0.8)]
EDGE = 1e-6  # ASSUMED bypass / edge leak per stage, same as the mechanical blades
B = {'note': 'a Faraday isolator blocks light running backward along its axis all the time, so it passes a steady forward beam; it does nothing to stray light that already runs forward inside its acceptance (f_co share)'}
rev = {}
for nm, I, IL in ISOS:
    Lr = 10 ** (-I / 10) + EDGE
    for K in [1, 2, 3, 4]:
        rev['%s_K%d' % (nm, K)] = dict(reverse_leak_per_stage=V(Lr, 'MODELED'), reverse_only_dB=V(total_dB(STRAY_BASE * Lr ** K), 'MODELED'),
            gain_over_shared_box_dB=V(total_dB(STRAY_BASE * Lr ** K) - typ, 'MODELED'),
            forward_transmission=V(10 ** (-K * IL / 10), 'MODELED'), forward_duty=V(1.0, 'DERIVED'))
B['reverse_paths_only_f_co_0'] = rev
# forward co-moving stray share sweep
def diode_total(nm, K, f, rx='open', mech=0):
    I, IL = [(i, l) for n, i, l in ISOS if n == nm][0]
    Lr = 10 ** (-I / 10) + EDGE
    Tf = 10 ** (-K * IL / 10)
    sf = SMF_FACTOR if rx == 'smf' else 1.0
    st = STRAY_BASE * sf * ((1 - f) * Lr ** K * lk ** mech + f * Tf * lk ** mech)
    return st
cof = {}
for f in [0.0, 1e-8, 1e-6, 1e-4, 1e-3, 1e-2]:
    for rx in ['open', 'smf']:
        st = diode_total('dual_stage_55dB_IL0p8', 3, f, rx)
        cof['f%g_%s' % (f, rx)] = dict(stray_only_dB=V(total_dB(st), 'MODELED'), with_300K_glow_dB=V(total_dB(st + glow(300, rx)), 'MODELED'))
B['dual_stage_K3_f_co_sweep'] = cof
Tf3 = 10 ** (-3 * 0.8 / 10)
need = 10 ** (-THR / 10)
B['f_co_max_for_one_photon_line_open'] = V(need / (STRAY_BASE * Tf3), 'DERIVED', 'dual stage K3, open detector, stray only')
B['f_co_max_for_one_photon_line_smf'] = V(need / (STRAY_BASE * SMF_FACTOR * Tf3), 'DERIVED', 'dual stage K3, single-mode fiber spatial filter')
# hybrid: diode stack plus one mechanical blade chamber (packets again, but co-moving stray now meets a closed gate)
hyb = {}
for K in [1, 2, 3]:
    for f in [1e-4, 1e-2]:
        st = diode_total('dual_stage_55dB_IL0p8', K, f, 'open', mech=1)
        hyb['dual_K%d_plus_1_blade_f%g' % (K, f)] = V(total_dB(st), 'MODELED')
B['hybrid_diodes_plus_1_blade_open_stray_only_dB'] = hyb
# throughput compare
B['throughput_compare'] = dict(diode_dual_K3_steady=V(Tf3, 'MODELED'), diode_single_K3_steady=V(10 ** (-1.5 / 10), 'MODELED'),
    blade_lock_duty_0p1s_cycle_wave3=V(0.48, 'MODELED'), mems_lock_duty_1ms_wave3=V(0.498, 'MODELED'), pockels_lock_duty_10us_wave3=V(0.498, 'MODELED'))
# Faraday rotation drift with temperature and wavelength
CT = 0.07; CL = 0.06  # ASSUMED deg/K and deg/nm rotation error for a garnet rotator; needs a datasheet
drift = {}
for dT in [0, 10, 25, 40]:
    for dl in [0, 10, 20, 40]:
        d = math.radians(CT * dT + CL * dl)
        Lr1 = math.sin(d) ** 2 + 10 ** (-38 / 10) + EDGE
        Lr2 = (math.sin(d) ** 2 + 10 ** (-27.5 / 10) + EDGE / 2) ** 2  # dual stage = two 27.5 dB cores in series ASSUMED split
        drift['dT%d_dlam%dnm' % (dT, dl)] = dict(rotation_error_deg=V(CT * dT + CL * dl, 'MODELED'), single_stage_isolation_dB=V(dB(Lr1), 'MODELED'),
            dual_stage_isolation_dB=V(dB(Lr2), 'MODELED'), forward_loss_from_error=V(1 - math.cos(d) ** 2, 'MODELED'),
            dual_K3_reverse_only_dB=V(total_dB(STRAY_BASE * Lr2 ** 3), 'MODELED'))
B['rotation_drift'] = drift
# photodiode catchers on the isolator reject port and in each chamber
NEP = 2e-14; BW = 1e3; ETA_C = 0.9; ZTH = 6.0  # ASSUMED InGaAs NEP W/rtHz, 1 kHz, catch share, 6 sigma threshold
sig = NEP * math.sqrt(BW)
def Q(x):
    return 0.5 * math.erfc(x / math.sqrt(2))
Pmin = ZTH * sig / ETA_C
pdet = {}
for P in [1e-13, 3e-13, 1e-12, 3e-12, 1e-11]:
    pdet['P%gW' % P] = V(Q(ZTH - ETA_C * P / sig), 'MODELED')
leak_mech = PSIG * 2e-6
B['photodiode_catchers'] = dict(noise_W=V(sig, 'DERIVED'), min_reverse_injection_W_6sigma=V(Pmin, 'DERIVED'),
    min_injection_below_1mW_dB=V(dB(Pmin / PSIG), 'DERIVED'), detect_probability_vs_injected_W=pdet,
    false_alarm_per_window=V(Q(ZTH), 'DERIVED'), closed_blade_leak_W_at_1mW=V(leak_mech, 'DERIVED'),
    closed_blade_leak_monitor_snr=V(leak_mech / sig, 'DERIVED'),
    catcher_face_return=V(0.01 * 1e-3, 'ASSUMED', 'AR face 0.01 x tilt coupling 1e-3; returns toward the output side, not the receiver'))
OUTJ['B_diode_light_gates'] = B

# ---------------- C. dual diamond cones into the crystal resonance trap ----------------
ND = 2.39  # ASSUMED, near published diamond index at 1550 nm (about 2.38 to 2.39)
C = {'diamond_index': V(ND, 'ASSUMED'), 'critical_angle_deg': V(math.degrees(math.asin(1 / ND)), 'DERIVED')}
C['snell_internal_deg'] = {'ext%d' % a: V(math.degrees(math.asin(math.sin(math.radians(a)) / ND)), 'DERIVED') for a in [5, 10, 20, 30, 40, 60, 80, 89]}
def tmm(ns, ds, lam, th0, pol, n0=1.0, nsub=1.5):
    s0 = n0 * math.sin(th0)
    def ct(n):
        nc = cmath.sqrt(n * n - s0 * s0)
        if nc.imag > 0:
            nc = -nc
        return nc / n
    def eta(n):
        return n * ct(n) if pol == 's' else n / ct(n)
    a, b, cc, d = 1 + 0j, 0j, 0j, 1 + 0j
    for n, t in zip(ns, ds):
        dl = 2 * math.pi * n * t * ct(n) / lam; e = eta(n)
        m11 = cmath.cos(dl); m12 = 1j * cmath.sin(dl) / e; m21 = 1j * e * cmath.sin(dl); m22 = m11
        a, b, cc, d = a * m11 + b * m21, a * m12 + b * m22, cc * m11 + d * m21, cc * m12 + d * m22
    e0 = eta(n0 + 0j); es = eta(nsub + 0j)
    Bm = a + b * es; Cm = cc + d * es
    r = (e0 * Bm - Cm) / (e0 * Bm + Cm); t = 2 * e0 / (e0 * Bm + Cm)
    return abs(r) ** 2, (es.real / e0.real) * abs(t) ** 2
NH, NL, NSUB = 2.35, 1.45, 1.5
def bragg(N, lam0, nH=NH, nL=NL):
    ns, ds = [], []
    for _ in range(N):
        ns += [nH, nL]; ds += [lam0 / (4 * nH), lam0 / (4 * nL)]
    return ns, ds
def defect_stack(N1, k):
    ns, ds = bragg(N1, LAM)
    ns += [complex(1.45, -k)]; ds += [LAM / (2 * 1.45)]
    bn, bd = bragg(16, LAM, NL, NH)
    return ns + bn, ds + bd
def absorb_u(ns, ds, u, n0):
    th = math.asin(u / n0)
    out = 0.0
    for pol in ['s', 'p']:
        Rr, T = tmm(ns, ds, LAM, th, pol, n0, NSUB)
        out += 0.5 * (1 - Rr - T)
    return out
def best_stack(n0):
    best = None
    for N1 in range(1, 8):
        for j in range(61):
            k = 10 ** (-5 + j * 0.05)
            ns, ds = defect_stack(N1, k)
            a = absorb_u(ns, ds, 0.0, n0)
            if best is None or a > best[0]:
                best = (a, N1, k)
    return best
A_air, N_air, k_air = best_stack(1.0)
A_dia, N_dia, k_dia = best_stack(ND)
ns_a, ds_a = defect_stack(N_air, k_air)
ns_d, ds_d = defect_stack(N_dia, k_dia)
C['trap_from_air'] = dict(front_pairs=V(N_air, 'MODELED'), k=V(k_air, 'MODELED'), peak=V(A_air, 'MODELED'),
    deg5=V(absorb_u(ns_a, ds_a, math.sin(math.radians(5)), 1.0), 'MODELED'), deg60=V(absorb_u(ns_a, ds_a, math.sin(math.radians(60)), 1.0), 'MODELED'))
C['trap_built_on_diamond'] = dict(front_pairs=V(N_dia, 'MODELED'), k=V(k_dia, 'MODELED'), peak=V(A_dia, 'MODELED'))
# invariance check: same u = n0 sin(theta) gives the same layer angles no matter what the entry medium is
inv = {}
for a in [2, 5, 10, 20, 60]:
    u = math.sin(math.radians(a))
    inv['air_deg%d' % a] = dict(u=V(u, 'DERIVED'), air_entry=V(absorb_u(ns_a, ds_a, u, 1.0), 'MODELED'),
        diamond_entry_same_u=V(absorb_u(ns_d, ds_d, u, ND), 'MODELED'),
        diamond_internal_deg=V(math.degrees(math.asin(u / ND)), 'DERIVED'))
C['same_u_same_angle_penalty'] = inv
C['flat_diamond_slab_note'] = 'a flat diamond slab in front of the stack changes nothing about the layer angles: n sin(theta) is conserved through flat layers, so the Bragg shift depends only on u'
# Lambertian averages
def lam_avg(ns, ds, n0, umax, M=240):
    s = 0.0
    for i in range(M):
        u = umax * math.sqrt((i + 0.5) / M)  # equal steps in u^2 = equal Lambertian weight
        s += absorb_u(ns, ds, u, n0)
    return s / M
avg = {}
for name, umax in [('hemisphere', 0.999), ('cone60', math.sin(math.radians(60))), ('cone20', math.sin(math.radians(20))),
                   ('cone5', math.sin(math.radians(5))), ('cone2', math.sin(math.radians(2))), ('cone1', math.sin(math.radians(1))), ('cone0p5', math.sin(math.radians(0.5)))]:
    a = lam_avg(ns_d, ds_d, ND, umax)
    avg[name] = dict(u_max=V(umax, 'DERIVED'), mean_absorption=V(a, 'MODELED'), mean_return=V(1 - a, 'MODELED'),
        return_vs_flat_cnt=V((1 - a) / R_CNT, 'MODELED'), area_growth_3d_from_cone60=V((math.sin(math.radians(60)) / umax) ** 2, 'DERIVED'),
        area_growth_2d_from_cone60=V(math.sin(math.radians(60)) / umax, 'DERIVED'))
C['lambertian_mean_absorption_trap_on_diamond'] = avg
# Fresnel on diamond and a single-layer AR coat
def fres(u, n1, n2):
    ti = math.asin(u / n1); tt = math.asin(u / n2)
    rs = (n1 * math.cos(ti) - n2 * math.cos(tt)) / (n1 * math.cos(ti) + n2 * math.cos(tt))
    rp = (n2 * math.cos(ti) - n1 * math.cos(tt)) / (n2 * math.cos(ti) + n1 * math.cos(tt))
    return 0.5 * (rs * rs + rp * rp)
nar = math.sqrt(ND)
fr = {}
for a in [0, 30, 60]:
    u = math.sin(math.radians(a))
    th = math.radians(a)
    Rs, _ = tmm([nar], [LAM / (4 * nar)], LAM, th, 's', 1.0, ND); Rp, _ = tmm([nar], [LAM / (4 * nar)], LAM, th, 'p', 1.0, ND)
    fr['deg%d' % a] = dict(bare=V(fres(u, 1.0, ND), 'DERIVED'), quarter_wave_AR=V(0.5 * (Rs + Rp), 'DERIVED'))
C['fresnel_air_to_diamond'] = fr
C['bare_face_vs_flat_cnt'] = V(fres(0, 1.0, ND) / R_CNT, 'DERIVED')
# 2D meridional ray trace of diamond tapers (TIR walls, air outside)
def trace(profile, u_in, NY=120, NA=240):
    # profile: list of (x, halfwidth) points, piecewise linear walls
    segs = []
    for (x0, a0), (x1, a1) in zip(profile[:-1], profile[1:]):
        segs.append((x0, a0, x1, a1))
    xin, ain = profile[0]; xout, aout = profile[-1]
    s_in = u_in / ND
    res = dict(exit=0, back=0, side=0, uout=[])
    for iy in range(NY):
        y0 = -ain + 2 * ain * (iy + 0.5) / NY
        for ia in range(NA):
            sn = -s_in + 2 * s_in * (ia + 0.5) / NA
            dx, dy = math.sqrt(1 - sn * sn), sn
            x, y = xin + 1e-12, y0
            for _ in range(2000):
                best = None
                if dx > 0:
                    t = (xout - x) / dx
                    best = (t, 'exit', None)
                elif dx < 0:
                    t = (xin - x) / dx
                    best = (t, 'back', None)
                for (x0, a0, x1, a1) in segs:
                    for sg in [1, -1]:
                        # wall: points (x0, sg a0) to (x1, sg a1)
                        ex, ey = x1 - x0, sg * (a1 - a0)
                        den = dx * ey - dy * ex
                        if abs(den) < 1e-15:
                            continue
                        wx, wy = x0 - x, sg * a0 - y
                        t = (wx * ey - wy * ex) / den
                        s = (wx * dy - wy * dx) / den
                        if t > 1e-10 and -1e-12 <= s <= 1 + 1e-12 and (best is None or t < best[0]):
                            L = math.hypot(ex, ey)
                            best = (t, 'wall', (-ey / L, ex / L))
                t, kind, nw = best
                x += dx * t; y += dy * t
                if kind == 'exit':
                    res['exit'] += 1; res['uout'].append(ND * abs(dy)); break
                if kind == 'back':
                    res['back'] += 1; break
                dn = dx * nw[0] + dy * nw[1]
                sin_i = math.sqrt(max(0.0, 1 - dn * dn))
                if sin_i < 1 / ND:
                    res['side'] += 1; break
                dx -= 2 * dn * nw[0]; dy -= 2 * dn * nw[1]
    return res
U60 = math.sin(math.radians(60)); U5 = math.sin(math.radians(5))
def summarize(r, uc):
    n = r['exit'] + r['back'] + r['side']
    within = sum(1 for u in r['uout'] if u <= uc)
    within2 = sum(1 for u in r['uout'] if u <= 2 * uc)
    return dict(exit_share=V(r['exit'] / n, 'MODELED'), back_share=V(r['back'] / n, 'MODELED'), side_loss_share=V(r['side'] / n, 'MODELED'),
        exit_within_target_u=V(within / n, 'MODELED'), exit_within_2x_target_u=V(within2 / n, 'MODELED'),
        max_u_out=V(max(r['uout']) if r['uout'] else 0, 'MODELED'))
ratio2d = U60 / U5
horn = {}
for Lr in [2, 5, 10, 20]:
    r = trace([(0.0, 1.0), (Lr * ratio2d, ratio2d)], U60)
    horn['L_over_wide_%d' % Lr] = summarize(r, U5)
C['horn_2d_neck_to_wide_60deg_to_5deg'] = dict(width_ratio_2d=V(ratio2d, 'DERIVED'), rows=horn)
funnel = {}
for ao in [0.6, 0.45, 0.3624, 0.3]:
    r = trace([(0.0, 1.0), (20.0, ao)], U60)
    funnel['neck_%g' % ao] = summarize(r, 9.9)
C['funnel_2d_wide_to_neck_60deg_input'] = dict(ideal_neck_2d=V(U60 / ND, 'DERIVED'), ideal_neck_area_3d=V((U60 / ND) ** 2, 'DERIVED'), rows=funnel)
dual = {}
for ao in [0.45, 0.3624]:
    r = trace([(0.0, 1.0), (20.0, ao), (20.0 + 10 * ratio2d, ratio2d)], U60)
    dual['neck_%g' % ao] = summarize(r, U5)
C['dual_cone_2d_funnel_neck_horn'] = dual
# collimated isolator reject beam into the trap (a known narrow beam, the trap's strong case)
C['collimated_beam_into_trap'] = {('u%g' % u): V(absorb_u(ns_d, ds_d, u, ND), 'MODELED') for u in [0.0, 0.005, 0.01, 0.02]}
# split paths after the neck
C['split_paths_note'] = 'splitting into N paths after the neck divides etendue by N per path but the summed collimator area is unchanged; the 8x8 channel gain (19.964 dB, Wave 3) is separate and geometric'
# diamond heat spreading, same sheet formula as Wave 3, 0.1 mm sheet, 1 mm spot to 10 mm
SP = {}
for mat, k, tg in [('glass', 1.4, 'ASSUMED'), ('copper', 398.0, 'PUBLISHED'), ('pyrolytic_graphite_in_plane', 1500.0, 'ASSUMED'), ('cvd_diamond', 2000.0, 'PUBLISHED')]:
    row = {'k': V(k, tg)}
    for P in [1e-3, 0.1, 1.0, 10.0]:
        row['P%gW_rise_K' % P] = V(P / (2 * math.pi * k * 1e-4) * math.log(10 / 0.5), 'DERIVED')
    SP[mat] = row
C['heat_spread_0p1mm_sheet'] = SP
OUTJ['C_diamond_cones'] = C

# ---------------- D. outward heat routing and reuse ----------------
Dd = {}
# glow sensitivity of an absorber in view
d1 = dB(glow(300, 'open')) - dB(glow(301, 'open'))
Dd['glow_floor_loss_dB_per_K_at_300K'] = V(d1, 'DERIVED')
gl = {}
for dT in [0.1, 1, 5, 10, 30]:
    gl['rise%gK' % dT] = dict(open_floor_dB=V(dB(glow(300 + dT, 'open')), 'DERIVED'), smf_floor_dB=V(dB(glow(300 + dT, 'smf')), 'DERIVED'))
Dd['glow_floor_vs_absorber_rise'] = gl
HF = [0.986818, 0.995749]  # MODELED Wave 3 fluorescence heat shares
# 063 dump cases: absorber heat, rise on diamond vs glass sheet, TEG harvest
def teg_eff(Th, Tc, ZT=1.0):
    m = math.sqrt(1 + ZT)
    return (Th - Tc) / Th * (m - 1) / (m + Tc / Th)
d063 = {}
for P in [1e-3, 0.1, 1.0]:
    q = P * HF[1]
    rg = q / (2 * math.pi * 1.4 * 1e-4) * math.log(20)
    rd = q / (2 * math.pi * 2000 * 1e-4) * math.log(20)
    d063['dump%gW' % P] = dict(heat_W=V(q, 'DERIVED'), rise_glass_K=V(rg, 'DERIVED'), rise_diamond_K=V(rd, 'DERIVED'),
        glow_open_floor_glass_dB=V(dB(glow(300 + rg, 'open')), 'DERIVED'), glow_open_floor_diamond_dB=V(dB(glow(300 + rd, 'open')), 'DERIVED'),
        teg_harvest_W_diamond_rise=V(q * teg_eff(300 + rd, 300), 'DERIVED'))
Dd['063_dump_heat'] = d063
Dd['063_shared_box_stray_W'] = V(STRAY_BASE * PSIG, 'DERIVED')
# 048 / 050 gel computing heat reuse (10 kW block)
QW = 10e3; Th = 333.15; Ta = 298.15  # ASSUMED 10 kW, 60 C coolant out, 25 C ambient
carnot = 1 - Ta / Th
r48 = dict(carnot=V(carnot, 'DERIVED'), orc_0p4_carnot_W=V(QW * 0.4 * carnot, 'MODELED'), teg_ZT1_W=V(QW * teg_eff(Th, Ta), 'DERIVED'),
    adsorption_chiller_cold_W_COP0p5=V(QW * 0.5, 'ASSUMED'))
LAT = 2.45e6 + 0.3e6; COPD = 0.7  # ASSUMED latent + binding J/kg, desiccant thermal COP
r48['desiccant_042_water_kg_per_h'] = V(QW * 3600 * COPD / LAT, 'MODELED')
r48['desiccant_water_kg_per_kWh_heat'] = V(3.6e6 * COPD / LAT, 'MODELED')
r48['tree_taper_peak_K_prior_run'] = V(7.01791, 'MODELED', 'from the Wave-2 leftovers run; even spread 10.9242 K')
r48['diamond_vs_copper_spreading_ratio'] = V(2000 / 398, 'DERIVED')
Tg = 288.15  # ASSUMED 15 C ground sink for 050
r48['050_ground_sink_carnot'] = V(1 - Tg / Th, 'DERIVED')
r48['050_orc_0p4_carnot_W_ground_sink'] = V(QW * 0.4 * (1 - Tg / Th), 'MODELED')
Dd['048_050_heat_reuse_10kW'] = r48
# 039 duct recovery
Dd['039_duct_recovery_10kW'] = dict(counterflow_eps0p8_W=V(QW * 0.8, 'ASSUMED'), crossflow_eps0p5_W=V(QW * 0.5, 'ASSUMED'), gain_W=V(QW * 0.3, 'DERIVED'))
# 041 battery
q41 = 5.0  # ASSUMED W per cell block
b41 = {}
for nm, Rt in [('plain', 4.0), ('edge_on_graphite_outward_fins', 1.5), ('diamond_entry_plus_graphite', 1.2)]:  # ASSUMED K/W
    dT = q41 * Rt
    b41[nm] = dict(rise_K=V(dT, 'DERIVED'), aging_rate_factor_2_per_10K=V(2 ** (dT / 10), 'MODELED'))
b41['aging_slowdown_fins_vs_plain'] = V(2 ** ((4.0 - 1.5) * q41 / 10), 'MODELED')
Dd['041_battery'] = b41
# 044 thermo-optic drift on Si3N4
DNDT = 2.45e-5; NG = 2.0; LW = 0.01  # PUBLISHED-class Si3N4 dn/dT (ASSUMED value), ASSUMED group index and 0.01 nm linewidth
dd = {}
for mat, k in [('glass', 1.4), ('silicon', 148.0), ('cvd_diamond', 2000.0)]:
    dT = 1e-3 / (4 * k * 5e-6)
    dd[mat] = dict(rise_K_1mW_5um=V(dT, 'DERIVED'), drift_nm=V(dT * 1550 * DNDT / NG, 'DERIVED'), drift_over_linewidth=V(dT * 1550 * DNDT / NG / LW, 'DERIVED'))
Dd['044_drift'] = dd
# 055 relay: isolator cost on transmission
Dd['055_relay'] = dict(relay_T_rib_grid=V(0.984033, 'MODELED'), with_single_stage_isolator=V(0.984033 * 10 ** (-0.05), 'MODELED'),
    bare_diamond_window_two_faces=V((1 - fres(0, 1.0, ND)) ** 2, 'DERIVED'))
# 062 diamond cone tip as solid immersion
na = {}
for NA in [1.5, 2.0, 2.3]:
    na['NA%g' % NA] = dict(spot_shrink_vs_NA1=V(NA, 'DERIVED'), evanescent_decay_nm=V(1550 / (4 * math.pi * math.sqrt(NA * NA - 1)), 'DERIVED'))
Dd['062_solid_immersion'] = dict(max_NA=V(ND, 'DERIVED'), rows=na)
# 064 seawater sink
Ts = 283.15
Dd['064_seawater_sink'] = dict(carnot_60C_to_10C=V(1 - Ts / Th, 'DERIVED'), orc_0p4_W_per_10kW=V(QW * 0.4 * (1 - Ts / Th), 'MODELED'))
OUTJ['D_heat_reuse'] = Dd

# ---------------- E. build chain on 063 (steady beam variants) ----------------
f_t = 1e-3  # ASSUMED forward co-moving share
E = {}
def tier(nm, K, rx, mech, Rb_scale, T):
    st = diode_total(nm, K, f_t, rx, mech) * Rb_scale
    return total_dB(st + glow(T, rx))
E['T1_today_2_single_isolators_open_300K'] = V(tier('single_stage_38dB_IL0p5', 2, 'open', 0, 1.0, 300), 'MODELED')
E['T1b_today_3_dual_isolators_smf_300K'] = V(tier('dual_stage_55dB_IL0p8', 3, 'smf', 0, 1.0, 300), 'MODELED')
cnt_scale = (R_CNT / R_PAINT) ** 2
E['T2_3_dual_isolators_cnt_smf_300K'] = V(tier('dual_stage_55dB_IL0p8', 3, 'smf', 0, cnt_scale, 300), 'MODELED')
E['_3_dual_isolators_cnt_smf_250K'] = V(tier('dual_stage_55dB_IL0p8', 3, 'smf', 0, cnt_scale, 250), 'MODELED')
tree_scale = (R_TREE_CNT / R_PAINT) ** 2
E['T3_hybrid_3_dual_plus_1_blade_tree_cnt_smf_77K_packets'] = V(tier('dual_stage_55dB_IL0p8', 3, 'smf', 1, tree_scale, 77), 'MODELED')
E['f_co_assumed'] = V(f_t, 'ASSUMED')
OUTJ['E_build_chain'] = E

with open(OUT, 'w') as fh:
    json.dump(OUTJ, fh, indent=1, sort_keys=True)
print('written', OUT)
