#!/usr/bin/env python3
import os, json, numpy as np, pandas as pd, healpy as hp, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = pd.read_csv(os.path.join(ROOT, 'data', 'primary_residuals.csv.gz'))
R = json.load(open(os.path.join(ROOT, 'scripts', 'results.json')))
nside = 8
pix = hp.ang2pix(nside, S.ra.values, S.dec.values, lonlat=True)
npix = hp.nside2npix(nside)
n = np.bincount(pix, minlength=npix); sres = np.bincount(pix, weights=S.res.values, minlength=npix)
m = np.full(npix, hp.UNSEEN); ok = n >= 30
m[ok] = sres[ok]/n[ok]   # mean residual handedness per pixel: + = more clockwise than expected, - = more anticlockwise
z = np.full(npix, hp.UNSEEN); z[ok] = (sres[ok]/n[ok]) / (1/np.sqrt(n[ok]))
o = R['overall']
plt.figure(figsize=(11, 6.5))
lim = 3.0
hp.mollview(z, fig=1, rot=(180, 0, 0), cmap='RdBu_r', min=-lim, max=lim, unit='', format='%.1f',
            title=f"Residual spin handedness, Galaxy Zoo 1 x SDSS DR16, N={o['N']} (pixels with >=30 galaxies, nside {nside})", hold=True)
hp.graticule(dpar=30, dmer=60, alpha=0.3)
ra0, de0 = o['dipole_ra'], o['dipole_dec']
hp.projplot(ra0, de0, 'k*', lonlat=True, markersize=18)
hp.projtext(ra0, de0, f"  best-fit dipole axis (CW side)\n  RA {ra0:.2f}, Dec {de0:.2f}, p={o['p_dipole']:.4f}", lonlat=True, fontsize=9)
hp.projplot((ra0+180) % 360, -de0, 'kx', lonlat=True, markersize=14, mew=3)
hp.projtext((ra0+180) % 360, -de0, "  antipode (ACW side)", lonlat=True, fontsize=9)
plt.figtext(0.5, 0.075, 'colour scale in sigma (-3 to +3): red = more clockwise than expected, blue = more anticlockwise (as seen from Earth)', ha='center', fontsize=10)
plt.figtext(0.5, 0.04, 'Equatorial coordinates, RA 180 at centre, RA increases to the left; grey = outside SDSS footprint. Each pixel: mean of (observed handedness minus control-model expectation) / (1/sqrt N).',
            ha='center', fontsize=8)
out = os.path.join(ROOT, 'skymap.png'); plt.savefig(out, dpi=130, bbox_inches='tight'); print(out, int(ok.sum()))
