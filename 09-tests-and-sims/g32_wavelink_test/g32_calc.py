#!/usr/bin/env python3
# G32 wave-link test for MYSTERIUM-GEM-001. Reads staged_gem files read-only; writes only in this folder.
import json, math, os
os.chdir('/workspace/g32_wavelink_test')
R = repr
rb = json.load(open('/workspace/rev6-prov/staged_gem/res_boost.json'))
CN = ['worst','normal','best']
out = {}
# ---------- old model
IOSH = dict(worst=0.10, normal=0.15, best=0.25)
IOSV = dict(worst=0.10, normal=0.30, best=0.50)
old_g = {c: 1.0/(1.0-IOSH[c]*IOSV[c]) for c in CN}
out['old'] = dict(IOSH=IOSH, IOSV=IOSV, g=old_g)
# baselines from res_boost.json
B = {}
for s in rb['stack']:
    st = s['steps']
    B[(s['case'], s['variant'])] = dict(budget=s['budget'], crystal=s['crystal_budget'],
        chain0=st[0]['chain'], chain_b4=(st[-2]['chain'] if s['variant']=='light' else 1.0))
# ---------- published energies per bit (pJ/bit), TX+RX unless noted
WIRED = {  # pin / die-to-die / TSV baselines
 'UCIe-AP 3 nm (0.29 pJ/b)': 0.29,
 'UCIe-SP 3 nm organic substrate, 5/15/25 mm (0.52 pJ/b)': 0.52,
 '3D D2D vertical interface 28/40 nm, mean of 0.74 and 0.81 pJ/b': (0.74+0.81)/2,
 'LIPINCON parallel D2D 7 nm (0.56 pJ/b)': 0.56,
 'TSV 3D link, 65 nm table value (0.125 pJ/b)': 0.125,
 'serial chip-to-chip I/O, 65 nm table value (5.0 pJ/b)': 5.0,
}
LIGHT = {
 'VCSEL device only, 25 Gb/s (56 fJ/b) - device, not full link': 0.056,
 'photonic interface, 65 nm table value (0.43 pJ/b)': 0.43,
 'microLED transmitter only, 10 Gb/s (~1 pJ/b) - TX only': 1.0,
 'complete VCSEL link 40-56 Gb/s (~4.5 pJ/b)': 4.5,
}
RADIO = {
 '60 GHz OOK transceiver, 45 nm, 17 Gb/s (0.23 TX + 0.36 RX = 0.59 pJ/b)': 0.59,
 '60 GHz OOK transceiver, 65 nm, 12.5 Gb/s (2.65 pJ/b)': 2.65,
 'sub-THz dielectric-waveguide link, 65 nm, 10 Gb/s, 46.2 mm (0.32 pJ/b) - guided, not through gel': 0.32,
 '260 GHz CMOS transceiver chip-to-chip (58.65 pJ/b)': 58.65,
}
def saving(Ew, Ep): return 1.0 - Ew/Ep
def gain(f, s):
    x = 1.0 - f*s
    return 1.0/x if x > 0 else float('inf')
# published wired baselines for the cases: worst = lowest wired energy (TSV 0.125), normal = UCIe-AP 0.29, best = serial I/O 5.0
PIN = dict(worst=0.125, normal=0.29, best=5.0)
# wave link energy: worst = complete VCSEL link 4.5 (highest practical optical), normal = microLED TX 1.0, best = photonic 0.43
# radio alternative reported separately
WL_L = dict(worst=4.5, normal=1.0, best=0.43)
WL_R = dict(worst=58.65, normal=2.65, best=0.59)
sav_L = {c: saving(WL_L[c], PIN[c]) for c in CN}
sav_R = {c: saving(WL_R[c], PIN[c]) for c in CN}
out['published_saving'] = dict(PIN=PIN, WL_light=WL_L, WL_radio=WL_R, sav_light=sav_L, sav_radio=sav_R)
# full pairwise matrix (saving), independent of case
mat = {}
for wn, Ew in list(LIGHT.items())+list(RADIO.items()):
    mat[wn] = {pn: saving(Ew, Ep) for pn, Ep in WIRED.items()}
out['matrix'] = mat
# ---------- I/O share: no published module-level figure found; bracket by assumed values, plus the break-even share
# gain with published saving but old assumed I/O share (keeps one assumption, flagged)
g_L_oldf = {c: gain(IOSH[c], sav_L[c]) for c in CN}
g_R_oldf = {c: gain(IOSH[c], sav_R[c]) for c in CN}
out['g_light_oldf'] = g_L_oldf; out['g_radio_oldf'] = g_R_oldf
# implied I/O share if the whole wave saving acted: break-even share f where gain = 1 -> only s = 0; share needed for old gain:
need = {}
for c in CN:
    # f such that 1/(1-f*s) = old_g  -> f = (1 - 1/old_g)/s
    for nm, s in (('light', sav_L[c]), ('radio', sav_R[c])):
        need[(c, nm)] = ((1.0 - 1.0/old_g[c]) / s) if s > 0 else None
out['share_needed_for_old_gain'] = {f'{c}|{n}': v for (c,n), v in need.items()}
# ---------- compute results
def results(g):
    res = {}
    for c in CN:
        bl = B[(c,'light')]; bw = B[(c,'wired')]
        L0 = bl['budget']*bl['chain0']; LB4 = bl['budget']*bl['chain_b4']
        W0 = bw['budget']*1.0
        cryst = bl['crystal']; cryst_b = cryst*g[c]
        res[c] = dict(
          gain=g[c],
          light_nowave_W=L0, light_wave_W=L0*g[c], light_ratio_crystal=L0*g[c]/cryst,
          boosted_nowave_W=LB4, boosted_wave_W=LB4*g[c],
          boosted_ratio_crystal=LB4*g[c]/cryst,
          boosted_ratio_crystal_wavelinked=LB4*g[c]/cryst_b,
          boosted_nowave_ratio_crystal=LB4/cryst,
          wired_wave_W=W0*g[c], wired_ratio_crystal=W0*g[c]/cryst,
          crystal_wavelinked_W=cryst_b)
    return res
out['res_old'] = results(old_g)
out['res_light'] = results(g_L_oldf)
out['res_radio'] = results(g_R_oldf)
# upper bound on gain: I/O share -> 1 (all module heat is I/O) with best positive saving; and share = 0.5 as a generous bracket
for nm, sv in (('light', sav_L), ('radio', sav_R)):
    out['bound_'+nm] = {c: dict(f1=(gain(1.0, sv[c]) if sv[c] < 1 else None), f05=gain(0.5, sv[c])) for c in CN}
# ---------- module spacing (link distance), normal loading G07: 12580.165419145998 modules in 2.7436644 litres, R 100 um
N = 12580.165419145998; V = 2.7436644e-3  # m3
n = N/V
dnn = 0.5539602787 * n**(-1.0/3.0)   # mean nearest-neighbour distance, Poisson points [DERIVED, Clark and Evans 1954 constant]
# mean centre spacing n^(-1/3)
dsp = n**(-1.0/3.0)
out['spacing'] = dict(n_per_m3=n, d_nn_m=dnn, d_spacing_m=dsp)
# optical limit share 0.009241962407465937 for R 100 um
for phi, lab in ((1.920631170572875e-05,'needed R100um 0.01W'), (0.009241962407465937,'optical limit one wall'), (0.018483924814931874,'optical limit two walls')):
    nn = phi/(4.0/3.0*math.pi*(100e-6)**3)
    out['spacing'][lab] = dict(phi=phi, n=nn, d_nn=0.5539602787*nn**(-1/3), d_sp=nn**(-1/3))
# ---------- optical attenuation of PDMS/silicone over link distances
# 0.019 dB/cm at 850 nm [PUBLISHED]; commercial polysiloxane waveguide 0.04 dB/cm at 850 nm [PUBLISHED]
def frac_loss_db(db_per_cm, d_m):
    db = db_per_cm*d_m*100.0
    return db, 1.0-10**(-db/10.0)
opt_att = {}
dists = {'nearest neighbour, needed loading': dnn, 'nearest neighbour, optical limit': out['spacing']['optical limit one wall']['d_nn'],
         'graphite sheet spacing, normal optimum 1.241551426868529 mm': 1.241551426868529e-3, 'layer thickness 10 mm': 10e-3, 'prism path 20 mm': 20e-3}
for lab, d in dists.items():
    opt_att[lab] = dict(d_m=d, db_0019=frac_loss_db(0.019, d), db_004=frac_loss_db(0.04, d))
out['opt_att'] = opt_att
# module blocking of a link: extinction 3 phi /(4 R) per m [DERIVED, G07]; share of link blocked over distance d
blk = {}
for phi, lab in ((1.920631170572875e-05,'needed'), (0.009241962407465937,'optical limit')):
    mu = 3*phi/(4*100e-6)
    blk[lab] = {dl: 1.0-math.exp(-mu*d) for dl, d in dists.items()}
    blk[lab]['mu_per_m'] = mu
out['blocking'] = blk
# ---------- radio loss in dielectric (PDMS) : power attenuation alpha = (pi f / c) sqrt(er) tan d  [Np/m], dielectric loss only
c0 = 299792458.0
pdms = {1e9:(2.91,0.068), 10e9:(2.75,0.048), 60e9:None, 100e9:(2.59,0.0445), 200e9:(2.57,0.048)}
# 60 GHz not tabulated; interpolate linearly in log f between 10 and 100 GHz for er and tan d [DERIVED interpolation, flagged]
def interp(f):
    f1,f2 = 10e9,100e9
    (e1,t1),(e2,t2) = pdms[f1], pdms[f2]
    x = math.log(f/f1)/math.log(f2/f1)
    return e1+(e2-e1)*x, t1+(t2-t1)*x
pdms[60e9] = interp(60e9)
rad = {}
for f,(er,td) in pdms.items():
    a_np = math.pi*f/c0*math.sqrt(er)*td
    a_db_m = a_np*8.685889638065035
    lam = c0/(f*math.sqrt(er))
    row = dict(er=er, tand=td, alpha_db_per_m=a_db_m, lambda_m=lam)
    for lab,d in dists.items():
        db = a_db_m*d
        fspl_db = 20*math.log10(4*math.pi*d/lam)  # free-space spreading in the dielectric, far field [DERIVED]
        row[lab] = dict(diel_db=db, spread_db=fspl_db, d_over_lambda=d/lam)
    rad[f] = row
out['radio'] = {f'{f/1e9:g} GHz': v for f,v in rad.items()}
json.dump(out, open('g32_results.json','w'), indent=1)
print('ok')
