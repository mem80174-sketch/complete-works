#!/usr/bin/env python3
"""Private galaxy-spin test, hypothesis #1 (lopsided space). Reads data/gz1_ra*.csv from SkyServer DR16 zooSpec joins.
All numbers in RESULTS come from outputs of this script (results.json)."""
import glob, json, sys, os
import numpy as np, pandas as pd
from scipy import stats
from scipy.spatial import cKDTree
from scipy.special import sph_harm_y
from astropy.cosmology import FlatLambdaCDM
import astropy.units as u

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rng = np.random.default_rng(20261210)
NSHUF = int(os.environ.get('NSHUF', 2000))
OUT = {}

# ---------- load ----------
fr = []
for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'gz1_ra*.csv'))):
    fr.append(pd.read_csv(f, skiprows=1))
d = pd.concat(fr, ignore_index=True)
OUT['rows_downloaded'] = int(len(d))
for c in d.columns:
    if c not in ('specobjid', 'objid'): d[c] = pd.to_numeric(d[c], errors='coerce')
d = d.drop_duplicates('specobjid')
OUT['rows_unique_specobjid'] = int(len(d))
# duplicate photometric objects (same objid, several spectra): keep the one with most votes
d = d.sort_values('nvote', ascending=False).drop_duplicates('objid')
OUT['rows_unique_objid'] = int(len(d))
good = d.zspec.notna() & (d.zWarning == 0) & (d.zspec > 0.005) & (d.zspec < 0.35)
d = d[good].copy()
OUT['rows_good_z'] = int(len(d))

# ---------- geometry ----------
cosmo = FlatLambdaCDM(H0=100, Om0=0.3)  # distances in Mpc/h
d['dc'] = cosmo.comoving_distance(d.zspec.values).value
ra = np.radians(d.ra.values); de = np.radians(d.dec.values)
nvec = np.stack([np.cos(de)*np.cos(ra), np.cos(de)*np.sin(ra), np.sin(de)], 1)
d['logR50kpc'] = np.log10(np.clip(d.petroR50_r.values, 1e-3, None) * cosmo.kpc_comoving_per_arcmin(d.zspec.values).value/60.0/(1+d.zspec.values))  # physical kpc/h
d['mass'] = d.lgm_tot_p50.where(d.lgm_tot_p50 > 5)

# ---------- local filament direction (own estimate; Tempel 2014 catalogue host unavailable) ----------
# 2D: neighbours within |dv|<600 km/s and projected comoving separation 0.3-3 Mpc/h; tangent-plane inertia tensor.
X = nvec * d.dc.values[:, None]
tree = cKDTree(X)
cz = 299792.458 * d.zspec.values
east = np.stack([-np.sin(ra), np.cos(ra), np.zeros_like(ra)], 1)
north = np.stack([-np.sin(de)*np.cos(ra), -np.sin(de)*np.sin(ra), np.cos(de)], 1)
RMAX = 3.0
nb_lists = tree.query_ball_point(X, r=np.sqrt(RMAX**2 + (600/100.)**2 * 1.0))
filpa = np.full(len(d), np.nan); fille = np.full(len(d), np.nan); filn = np.zeros(len(d), int)
dcv = d.dc.values
for i, nb in enumerate(nb_lists):
    nb = np.asarray(nb); nb = nb[nb != i]
    if len(nb) < 5: continue
    nb = nb[np.abs(cz[nb] - cz[i]) < 600]
    if len(nb) < 5: continue
    off = nvec[nb] * dcv[i]  # project neighbours to the distance of galaxy i (transverse offsets)
    dx = (off - nvec[i]*dcv[i])
    xe = dx @ east[i]; xn = dx @ north[i]
    rp = np.hypot(xe, xn); m = (rp > 0.3) & (rp < RMAX)
    if m.sum() < 5: continue
    xe, xn = xe[m], xn[m]
    T = np.array([[np.mean(xe*xe), np.mean(xe*xn)], [np.mean(xe*xn), np.mean(xn*xn)]])
    w, v = np.linalg.eigh(T)
    major = v[:, 1]
    filpa[i] = np.degrees(np.arctan2(major[0], major[1])) % 180.0  # E of N
    fille[i] = (w[1]-w[0])/(w[1]+w[0]); filn[i] = m.sum()
d['filpa'] = filpa; d['fil_e'] = fille; d['fil_n'] = filn

# ---------- handedness labels ----------
# Land et al. 2008 (MNRAS 388, 1686), Table 2 average class weights, monochrome (Z,S) = (5.525, 6.032), mirrored (Z,S) = (5.646, 5.942).
Zm, Sm, Zr, Sr = 5.525, 6.032, 5.646, 5.942
b_vote = np.sqrt((Sm*Sr)/(Zm*Zr))  # multiplicative extra weight given to the S-wise (anticlockwise) button
true_ratio = np.sqrt((Sm*Zr)/(Zm*Sr))
OUT['land_table2'] = dict(Z_mono=Zm, S_mono=Sm, Z_mirror=Zr, S_mirror=Sr, b_vote=b_vote, implied_true_S_over_Z=true_ratio)
def labels(df, thr, method):
    pcw, pacw = df.p_cw.values, df.p_acw.values
    if method == 'raw':
        cw = pcw >= thr; acw = pacw >= thr
    elif method == 'land':  # Land et al. 2008 sec 2.3: Z-wise clean criterion lowered 0.80 -> 0.78 (superclean 0.95 -> 0.94)
        cwthr = {0.8: 0.78, 0.95: 0.94}[thr]
        cw = pcw >= cwthr; acw = pacw >= thr
    elif method == 'landx':  # extension (not in Land et al.): CW threshold lowered by the Land shift, linearly interpolated/extrapolated
        shift = 0.02 + (thr - 0.80)*(0.01 - 0.02)/(0.95 - 0.80)   # 0.80 -> 0.02, 0.95 -> 0.01
        cw = pcw >= thr - shift; acw = pacw >= thr
    s = np.zeros(len(df)); s[cw] = 1.0; s[acw] = -1.0; s[cw & acw] = 0
    return s  # +1 = CW (Z-wise), -1 = ACW (S-wise), as seen from Earth

def binom(ncw, nacw):
    n = ncw + nacw
    return dict(N=int(n), CW=int(ncw), ACW=int(nacw), frac_ACW=nacw/n if n else None,
                excess_ACW=(nacw-ncw)/n if n else None,
                p_two_sided=float(stats.binomtest(int(nacw), int(n), 0.5).pvalue) if n else None)

lean = {}
for method, thrs in [('raw', [0.7, 0.8, 0.9, 0.95]), ('land', [0.8, 0.95]), ('landx', [0.7, 0.9])]:
    for thr in thrs:
        s = labels(d, thr, method)
        lean[f'{method}_{thr}'] = binom((s == 1).sum(), (s == -1).sum())
OUT['net_lean'] = lean

# ---------- pick primary sample ----------
PRIMARY = ('land', 0.8)
d['s'] = labels(d, PRIMARY[1], PRIMARY[0])
S = d[d.s != 0].copy()
OUT['primary_sample'] = f'{PRIMARY[0]} threshold {PRIMARY[1]}'
OUT['N_primary'] = int(len(S))

# ---------- control 1: spin-filament alignment from position angle (does the mass flip show?) ----------
def align_test(df, label):
    m = df.filpa.notna() & (df.fil_e > 0.3) & (df.expAB_r < 0.7) & (df.expAB_r > 0) & df.mass.notna() & (df.zspec < 0.12)
    t = df[m]
    psi = np.radians((t.expPhi_r.values - t.filpa.values))
    c2 = np.cos(2*psi)  # +1: galaxy major axis along filament (spin axis perpendicular); -1: major axis across filament (spin axis parallel)
    res = {}
    bins = [(-1, 10.0), (10.0, 10.5), (10.5, 11.0), (11.0, 99)]
    for lo, hi in bins:
        mm = (t.mass.values >= lo) & (t.mass.values < hi)
        x = c2[mm]; n = len(x)
        if n < 50: res[f'{lo}-{hi}'] = dict(N=int(n)); continue
        # null: shuffle galaxy PAs against filament PAs
        obs = x.mean()
        ga = t.expPhi_r.values[mm]; fp = t.filpa.values[mm]
        null = np.array([np.cos(2*np.radians(rng.permutation(ga) - fp)).mean() for _ in range(NSHUF)])
        p = (np.sum(np.abs(null) >= abs(obs)) + 1)/(NSHUF + 1)
        res[f'{lo}-{hi}'] = dict(N=int(n), mean_cos2psi=float(obs), null_sd=float(null.std()), p_two_sided=float(p),
                                 reading=('spin axis tends PARALLEL to filament' if obs < 0 else 'spin axis tends PERPENDICULAR to filament'))
    return res
spirals = d[(d.p_cs >= 0.8) | (d.p_cw >= 0.8) | (d.p_acw >= 0.8)]
OUT['align_spirals_all'] = align_test(spirals, 'spirals')
ell = d[d.p_el >= 0.8]
OUT['align_ellipticals'] = align_test(ell, 'ellipticals')
OUT['align_all_galaxies'] = align_test(d, 'all')
OUT['N_filament_estimated'] = int(d.filpa.notna().sum())

# ---------- control 2: handedness model (logistic) vs filament, mass, size, axis ratio ----------
def design(df):
    psi = np.radians(df.expPhi_r.fillna(0).values - df.filpa.fillna(0).values)
    has = (df.filpa.notna() & (df.fil_e > 0.3)).astype(float).values
    mass = df.mass.fillna(df.mass.median()).values
    cols = [np.ones(len(df)), has*np.cos(2*psi), has*np.sin(2*psi), has*np.cos(2*psi)*(mass-10.5), has,
            mass-10.5, (mass-10.5)**2, df.logR50kpc.fillna(df.logR50kpc.median()).values,
            df.expAB_r.fillna(0.7).values, df.petroMag_r.fillna(17).values - 17]
    return np.stack(cols, 1)
from scipy.optimize import minimize
A = design(S); y = (S.s.values > 0).astype(float)
def nll(beta):
    z = A @ beta; return np.sum(np.logaddexp(0, z) - y*z)
def grad(beta):
    p = 1/(1+np.exp(-(A @ beta))); return A.T @ (p - y)
fit = minimize(nll, np.zeros(A.shape[1]), jac=grad, method='BFGS')
beta = fit.x
p_hat = 1/(1+np.exp(-(A @ beta)))
nll0 = nll(np.array([np.log(y.mean()/(1-y.mean()))] + [0]*(A.shape[1]-1)))
LR = 2*(nll0 - fit.fun); dof = A.shape[1]-1
names = ['const', 'cos2psi', 'sin2psi', 'cos2psi*mass', 'has_fil', 'mass', 'mass^2', 'logR50', 'axis_ratio', 'mag_r-17']
OUT['control_logit'] = dict(coefs=dict(zip(names, map(float, beta))), LR_stat=float(LR), dof=dof,
                            p_any_covariate=float(stats.chi2.sf(LR, dof)))
S['res'] = S.s.values - (2*p_hat - 1)   # residual handedness (observed minus control expectation), +: CW excess

# ---------- multipole machinery (weighted least squares on real positions) ----------
def real_ylm_basis(theta, phi, lmax):
    cols, lab = [], []
    for l in range(0, lmax+1):
        for m in range(-l, l+1):
            Y = sph_harm_y(l, abs(m), theta, phi)
            if m < 0: v = np.sqrt(2)*(-1)**m*Y.imag
            elif m == 0: v = Y.real
            else: v = np.sqrt(2)*(-1)**m*Y.real
            cols.append(v); lab.append((l, m))
    return np.stack(cols, 1), lab

def dipole_fit(nv, r):
    A = np.column_stack([np.ones(len(r)), nv])
    coef, *_ = np.linalg.lstsq(A, r, rcond=None)
    D = coef[1:]; amp = np.linalg.norm(D)
    dec_ = np.degrees(np.arcsin(D[2]/amp)); ra_ = np.degrees(np.arctan2(D[1], D[0])) % 360
    return coef[0], D, amp, ra_, dec_

def proj_matrix(A):  # coefficients = P @ r
    return np.linalg.pinv(A)

def analyse(sub, label, nshuf=NSHUF, do_bands=False, ref_axis=None):
    nv = np.stack([np.cos(np.radians(sub.dec))*np.cos(np.radians(sub.ra)), np.cos(np.radians(sub.dec))*np.sin(np.radians(sub.ra)), np.sin(np.radians(sub.dec))], 1)
    r = sub.res.values
    Ad = np.column_stack([np.ones(len(r)), nv]); Pd = proj_matrix(Ad)
    c = Pd @ r; amp = np.linalg.norm(c[1:])
    D = c[1:]; ra_ = float(np.degrees(np.arctan2(D[1], D[0])) % 360); dec_ = float(np.degrees(np.arcsin(D[2]/amp)))
    theta = np.radians(90 - sub.dec.values); phi = np.radians(sub.ra.values)
    Ay, lab = real_ylm_basis(theta, phi, 4); Qy, _ = np.linalg.qr(Ay); Py = Qy.T   # nested orthonormal basis, ordered by l
    blocks = {l: [k for k, (ll, m) in enumerate(lab) if ll == l] for l in range(1, 5)}
    def lpow(cyv):  # drop in residual sum of squares when adding multipole l on top of all lower l (real positions, partial sky)
        return {l: float(np.sum(cyv[blocks[l]]**2)) for l in range(1, 5)}
    pw = lpow(Py @ r)
    # null by label shuffle
    null_amp = np.empty(nshuf); null_pw = {l: np.empty(nshuf) for l in range(1, 5)}; null_mono = np.empty(nshuf)
    null_proj = np.empty(nshuf)
    for k in range(nshuf):
        rr = rng.permutation(r)
        cc = Pd @ rr; null_amp[k] = np.linalg.norm(cc[1:]); null_mono[k] = cc[0]
        if ref_axis is not None: null_proj[k] = cc[1:] @ ref_axis
        cyy = Py @ rr; pp = lpow(cyy)
        for l in range(1, 5): null_pw[l][k] = pp[l]
    pv = lambda obs, nul: float((np.sum(nul >= obs) + 1)/(len(nul) + 1))
    res = dict(N=int(len(r)), monopole=float(c[0]), dipole_amp=float(amp), dipole_ra=ra_, dipole_dec=dec_,
               p_dipole=pv(amp, null_amp), null_dipole_amp_median=float(np.median(null_amp)),
               multipole_power={l: pw[l] for l in range(1, 5)},
               p_multipole={l: pv(pw[l], null_pw[l]) for l in range(1, 5)})
    if ref_axis is not None:
        pr = float(D @ ref_axis); res['dipole_projection_on_overall_axis'] = pr
        res['p_projection_two_sided'] = float((np.sum(np.abs(null_proj) >= abs(pr)) + 1)/(nshuf+1))
    if do_bands:
        ax = D/amp
        mu = nv @ ax
        edges = np.linspace(-1, 1, 9)  # 8 bands in cos(angle) about the best-fit axis (equal-area)
        idx = np.clip(np.digitize(mu, edges)-1, 0, 7)
        bands = []
        for b in range(8):
            m = idx == b
            bands.append(dict(cos_lo=float(edges[b]), cos_hi=float(edges[b+1]), N=int(m.sum()),
                              mean_res=float(r[m].mean()) if m.sum() else None,
                              z=float(r[m].mean()/ (r[m].std(ddof=1)/np.sqrt(m.sum()))) if m.sum() > 2 else None))
        res['bands_about_axis'] = bands
        # band statistic after removing dipole: chi2 of band means of (r - dipole model); null: shuffle, refit axis each time
        def band_chi2(rr):
            cc = Pd @ rr; DD = cc[1:]; a = DD/np.linalg.norm(DD); muu = nv @ a
            rr2 = rr - Ad @ cc
            ii = np.clip(np.digitize(muu, edges)-1, 0, 7)
            chi = 0; signs = []
            for b in range(8):
                m = ii == b
                if m.sum() < 30: continue
                mb = rr2[m].mean(); chi += mb**2/(rr2[m].var(ddof=1)/m.sum()); signs.append(np.sign(mb))
            alt = int(np.sum(np.diff(signs) != 0))
            return chi, alt
        chi_obs, alt_obs = band_chi2(r)
        nc = np.empty(nshuf); na = np.empty(nshuf)
        for k in range(nshuf):
            nc[k], na[k] = band_chi2(rng.permutation(r))
        res['band_chi2_after_dipole'] = float(chi_obs); res['p_band_chi2'] = pv(chi_obs, nc)
        res['band_sign_changes'] = alt_obs; res['p_band_sign_changes_ge'] = pv(alt_obs, na)
    return res

OUT['overall'] = analyse(S, 'overall', do_bands=True)
o = OUT['overall']
ax0 = np.array([np.cos(np.radians(o['dipole_dec']))*np.cos(np.radians(o['dipole_ra'])), np.cos(np.radians(o['dipole_dec']))*np.sin(np.radians(o['dipole_ra'])), np.sin(np.radians(o['dipole_dec']))])

def layer_set(col, edges, name):
    out = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        sub = S[(S[col] >= lo) & (S[col] < hi)]
        r = analyse(sub, f'{name} {lo}-{hi}', nshuf=1000, ref_axis=ax0)
        r['range'] = [float(lo), float(hi)]
        # net lean in the bias-corrected labels for this layer
        r['net_lean_land'] = binom((sub.s == 1).sum(), (sub.s == -1).sum())
        r['mean_residual'] = float(sub.res.mean())
        out.append(r)
    return out
zq = np.quantile(S.zspec, [0, .25, .5, .75, 1]); zq[-1] += 1e-6
OUT['shells_z'] = layer_set('zspec', zq, 'z')
mq = [S.mass.min()-1e-6, 10.0, 10.5, 11.0, S.mass.max()+1e-6]
OUT['bins_mass'] = layer_set('mass', mq, 'mass')
sq = np.quantile(S.logR50kpc.dropna(), [0, .25, .5, .75, 1]); sq[-1] += 1e-6
OUT['bins_size'] = layer_set('logR50kpc', sq, 'size')

# robustness: other thresholds / methods (dipole only + net lean), residual = s - mean
rob = {}
for method, thr in [('raw', 0.8), ('raw', 0.7), ('raw', 0.9), ('landx', 0.7), ('landx', 0.9), ('land', 0.95)]:
    s = labels(d, thr, method); sub = d[s != 0].copy(); sub['res'] = s[s != 0] - s[s != 0].mean()
    r = analyse(sub, f'{method}{thr}', nshuf=1000, ref_axis=ax0)
    rob[f'{method}_{thr}'] = {k: r[k] for k in ['N', 'dipole_amp', 'dipole_ra', 'dipole_dec', 'p_dipole', 'p_multipole', 'dipole_projection_on_overall_axis', 'p_projection_two_sided']}
OUT['robustness'] = rob

# random-rotation null for the overall dipole: rotate the sky about the celestial pole by a random RA offset,
# give each galaxy the residual of the real galaxy nearest to its rotated position (match within 1 deg), refit.
# This keeps the footprint and the small-scale clustering of labels, unlike a plain shuffle.
nvS = np.stack([np.cos(np.radians(S.dec))*np.cos(np.radians(S.ra)), np.cos(np.radians(S.dec))*np.sin(np.radians(S.ra)), np.sin(np.radians(S.dec))], 1)
tS = cKDTree(nvS); rS = S.res.values
AdS = np.column_stack([np.ones(len(S)), nvS]); PdS = np.linalg.pinv(AdS)
amps = []; used = []
for k in range(1000):
    off = rng.uniform(20, 340)
    ra2 = np.radians(S.ra.values + off); de2 = np.radians(S.dec.values)
    q = np.stack([np.cos(de2)*np.cos(ra2), np.cos(de2)*np.sin(ra2), np.sin(de2)], 1)
    dist, j = tS.query(q)
    ok = dist < np.radians(1.0)
    if ok.sum() < 1000: continue
    cc = np.linalg.lstsq(AdS[ok], rS[j[ok]], rcond=None)[0]
    amps.append(np.linalg.norm(cc[1:])); used.append(ok.sum())
amps = np.array(amps)
OUT['overall']['rotation_null'] = dict(n_rotations=int(len(amps)), median_matched=float(np.median(used)),
    p_dipole_rotation=float((np.sum(amps >= OUT['overall']['dipole_amp'])+1)/(len(amps)+1)), null_amp_median=float(np.median(amps)))
d.to_csv(os.path.join(ROOT, 'data', 'derived_sample.csv.gz'), index=False, compression='gzip',
         columns=['objid', 'ra', 'dec', 'zspec', 'mass', 'logR50kpc', 'p_cw', 'p_acw', 'filpa', 'fil_e', 'fil_n'])
S[['ra', 'dec', 'zspec', 'mass', 's', 'res']].to_csv(os.path.join(ROOT, 'data', 'primary_residuals.csv.gz'), index=False, compression='gzip')
json.dump(OUT, open(os.path.join(ROOT, 'scripts', 'results.json'), 'w'), indent=1, default=float)
print(json.dumps(OUT, indent=1, default=float))
