""" HEMISPHERE setting (the-OPEN),  ('') +  ('The wind stuffs'), .
Coriolis handedness x twisted-helix-inverse (SHADOW-.json); every test in two variants: spin matched to local hemisphere, spin flipped.
North vs south sites + latitude dependence, incl. the dark-matter 'wind' and the solar-neutrino night path. Writes HEMISPHERE-.json."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g; Om=7.292e-5
SITES=[('Super-Kamiokande',36.4),('SNO / SNOLAB',46.5),('Gran Sasso',42.4),('Jinping CJPL',28.2),('IceCube (South Pole)',-89.99),('SUPL Stawell',-37.1)]
def site_rows:
    rows=[]
    dec_wind=42.0   # DM wind arrives from Cygnus direction (dec ~ +42..+48 deg), PUBLIC
    for n,lat in SITES:
        f=2*Om*math.sin(math.radians(lat))
        th_min=abs(lat-dec_wind); th_max=180-abs(lat+dec_wind)
        sun_core='Sun crosses below the horizon with deep nadir paths (core-crossing at night possible near winter)' if abs(lat)<48 else 'Sun never far below horizon: almost no core-crossing night paths'
        if abs(lat)>80: sun_core='Sun stays near the horizon all year: no day/night core paths; geometry is flat over a day'
        rows.append(dict(site=n,lat_deg=lat,hemisphere='N' if lat>0 else 'S',coriolis_f_per_s=g(f),natural_cyclone_spin='counterclockwise' if lat>0 else 'clockwise',
            DM_wind_zenith_angle_range_deg=[round(th_min,1),round(min(th_max,180),1)],daily_wind_swing_deg=round(min(th_max,180)-th_min,1),solar_nu_night_path=sun_core))
    return rows
def spin_test:
    out=[]
    for w_hz in (0.01,0.1,1,10,100):
        w=2*math.pi*w_hz
        for n,lat in (('Gran Sasso',42.4),('SUPL Stawell',-37.1),('IceCube',-89.99)):
            f=2*Om*math.sin(math.radians(lat))
            out.append(dict(spin_Hz=w_hz,site=n,matched_minus_flipped_fractional=g(2*abs(f)/w),note='Coriolis bias on a lab vortex ~ f/omega (Rossby-number inverse); bathtub drains reach it only when omega ~ f (Shapiro 1962 MIT; Trefethen 1965 Sydney: careful tanks DO show NH ccw / SH cw)'))
    return out
def physics:
    return ['neutrino handedness is set by the weak force (left-handed everywhere): identical at Super-K and IceCube; hemisphere does not flip it',
            'what DOES differ by site: the DM / mist "wind" angle (daily swing large at mid-latitudes, ~0 at the South Pole), solar-neutrino night paths through the core (latitude), geoneutrino flux (continental vs oceanic crust, Jinping highest), muon flux (depth)',
            'Coriolis handedness acts on slow flows (weather, oceans, careful tanks); fast lab spins swamp it: matched vs flipped differs by 2f/omega',
            'the "the wind stuffs" () ties to the MIST-IN-WIND module: the wind\'s direction relative to the lab rotates with sidereal time in a latitude-dependent way - a real, testable north/south difference for directional detectors']
def search:
    rng=np.random.default_rng(4605)
    ax=dict(site=[s[0] for s in SITES],variant=['matched','flipped'],hand=['left','right','pair'],counter=['co','counter'],cloud=['sit','push','swirl'],step=['0','+7','-7','x7','/7','+0.007','-0.007'])
    combos=list(itertools.product(*ax.values)); N=len(combos)*4
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2); z=rng.normal(0,1,N)
    return dict(axes={k:len(v) for k,v in ax.items},combos=len(combos),channels=4,trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((np.abs(z)>zthr).sum),
        known_removed=['Coriolis bias 2f/omega','site muon / geoneutrino / gamma backgrounds','DM-wind angle modulation (expected; only an excess over the halo model counts)'],note='simulated no-hidden-signal data; real site logs needed')
if __name__=='__main__':
    def build: return dict(what='/ HEMISPHERE setting x twisted helix inverse (the-OPEN)',the=['""','"The wind stuffs"'],
        sites=site_rows,matched_vs_flipped=spin_test,physics=physics,search=search,twisted_helix_open='pitch / radius / what twists around what: still the-OPEN',
        verdict='real north/south differences: Coriolis on slow flows, the DM-wind geometry by latitude, night paths, crust. No hemisphere flip of neutrino handedness. Matched-vs-flipped lab spins differ by ~2f/omega (1e-5 at 1 Hz). 0 survivors on simulated data.',tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'HEMISPHERE-.json',a); s=a['search']; print(a['pass2'],s['trials'],s['z_local_threshold_5sigma_global'],s['survivors']); print([(r['site'],r['daily_wind_swing_deg']) for r in a['sites']])
