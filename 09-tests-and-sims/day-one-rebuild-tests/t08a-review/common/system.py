"""Shared HyperID system model: power, conduction, circulation, links, compute."""
import json, math, os, sys
import numpy as np
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE,'common'))
from gelcell import cell
IN=json.load(open(os.path.join(HERE,'inputs.json')))
LD=IN['load']; Q=LD['wall_W']; H=LD['H_m']; TIN=LD['coolant_C']; TLIM=LD['limit_C']
FL=IN['fluids']; LK=IN['links']; CH=IN['baseline_chip']
OPS_PER_J=CH['fp8_dense_TFLOPS']*1e12/CH['power_W']
MEM_BITS_PER_J=CH['hbm_TBs']*8e12/CH['power_W']   # memory bits moved per joule of compute
GB_PER_W=CH['hbm_GB']/CH['power_W']
R_CP=2e-5   # m2K/W per face, liquid cold plate plus interface (assumed, swept)

def power(i=1, path=None):
    lc=IN['light_chain']; wc=IN['wired']; L=path if path is not None else lc['path_m']
    light=lc['ACDC'][i]*lc['driver'][i]*lc['emitter'][i]*lc['wall'][i]*math.exp(-lc['att'][i]*L)*lc['capture'][i]*lc['pv'][i]*lc['conv'][i]
    wired=lc['ACDC'][i]*wc['cable'][i]*lc['conv'][i]
    s=wc['share_of_module_power'][i]
    mix=1/(s/wired+(1-s)/light)
    return dict(light=light, wired=wired, wired_fix=mix, baseline=wired, share=s)

_cache={}
def R_face(p, ts, kg, kpar=1850, kperp=5.0, Hh=H, phi=0.0, kmod=None):
    key=(p,ts,kg,kpar,kperp,Hh,phi,kmod)
    if key in _cache: return _cache[key]
    r=cell(p,ts,Hh,kg,kpar,kperp,phi=phi,kmod=kmod,nx=40,ny=50)
    flux=1.0*(1-r['graphite_share'])*(Hh/2)
    _cache[key]=(r['Tmax']/flux, r['graphite_share'])
    return _cache[key]

def rise(Rf, area, heat=Q, rcp=R_CP, faces=2):
    """Hottest-plane rise above coolant. With two cooled faces each face carries half the heat."""
    return heat/area/faces*(Rf+rcp)

def max_heat(Rf, area, rcp=R_CP, faces=2):
    return (TLIM-TIN)/(Rf+rcp)*area*faces

def e_cu(Lmm):
    n=max(0, math.ceil(Lmm/LK['rep_mm'])-1)
    return LK['phy_fJ']+LK['wire_fJ_mm']*Lmm+LK['repeater_fJ']*n
def e_opt(Lmm, ov=None):
    ov=LK['cpo_fJ'] if ov is None else ov
    return ov+5*Lmm
def e_wl(Lmm): return LK['wireless_fJ']+0.5*Lmm

def circulate(fname, area, d, phi, u, heat=Q, Hh=H, pump_eff=0.3, hx_R=1e-5):
    """Fluid flows through a bed of modules along the layer. Ergun drag, Ranz-Marshall film,
    external heat exchanger of resistance hx_R m2K/W over the same footprint."""
    f=FL[fname]; L=math.sqrt(area); W=area/L
    eps=1-phi
    dp_L=150*f['mu']*(1-eps)**2*u/(eps**3*d**2)+1.75*f['rho']*(1-eps)*u*u/(eps**3*d)
    dp=dp_L*L
    vol=u*Hh*W
    Ppump=dp*vol/pump_eff
    Pr=f['mu']*f['cp']/f['k']
    Re=f['rho']*u*d/f['mu']
    h=(2+0.6*math.sqrt(Re)*Pr**(1/3))*f['k']/d
    a=6*phi*Hh/d
    dT_film=heat/area/(h*a)
    dT_fluid=heat/(vol*f['rho']*f['cp'])
    dT_hx=heat/area*hx_R
    return dict(u=u, flow_L_min=vol*6e4, dp_Pa=dp, pump_W=Ppump, film_K=dT_film, fluid_K=dT_fluid, hx_K=dT_hx, rise_K=dT_film+dT_fluid+dT_hx)

def best_flow(fname, area, d, phi, heat=Q, budget_K=30.0, **kw):
    """Lowest pump power that keeps the rise within budget_K."""
    best=None; low=None
    for u in np.geomspace(1e-4, 3.0, 160):
        c=circulate(fname, area, d, phi, float(u), heat, **kw)
        if low is None or c['rise_K']<low['rise_K']: low=c
        if c['rise_K']<=budget_K and (best is None or c['pump_W']<best['pump_W']): best=c
    return best or dict(low, unmet=True)

def compute(delivered_W, link_fJ, cross_share, extra_W=0.0, wall_W=Q):
    """Compute power left after paying for memory traffic that crosses links.
    link_fJ is the energy per bit of that traffic. cross_share is the fraction of memory traffic on it."""
    # The B200 figure already pays for its own HBM interface (500 fJ/bit), so only the difference is charged.
    link_per_compute_W = MEM_BITS_PER_J*cross_share*(link_fJ-LK['hbm_phy_fJ'])*1e-15
    comp=max(0.0, delivered_W-extra_W)/(1+link_per_compute_W)
    return dict(compute_W=comp, link_W=comp*link_per_compute_W, TFLOPS=comp*OPS_PER_J/1e12,
                TFLOPS_per_wall_W=comp*OPS_PER_J/1e12/wall_W, memory_GB=comp*GB_PER_W)
