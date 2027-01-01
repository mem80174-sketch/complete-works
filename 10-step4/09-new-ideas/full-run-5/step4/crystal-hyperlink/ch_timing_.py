""" TIMING AXIS for every hidden-sector branch (the-OPEN), - (9:54-). Dates from USNO (aa.usno.navy.mil/api/seasons and
/api/moon/phases, fetched 2026-12-04 ). Paper/PC run: timing is a SWEPT INPUT only; real-world tests are not part of 'maxed'.
PUBLIC inputs: yearly 1/r^2 flux modulation (e=0.0167 -> +/-3.34%), Super-K day/night asymmetry A_DN = -3.3% (8B, E > ~5 MeV; ~0 for 7Be per Borexino).
Writes TIMING-.json."""
import json,math,os,sys,datetime as dt
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g; UTC=dt.timezone.utc; PST=dt.timezone(dt.timedelta(hours=-8))
USNO=dict(solstice_2026=dt.datetime(2026,12,21,20,50,tzinfo=UTC),perihelion_2026=dt.datetime(2026,1,3,17,15,tzinfo=UTC),perihelion_2027=dt.datetime(2027,1,3,2,33,tzinfo=UTC),aphelion_2027=dt.datetime(2027,7,5,5,6,tzinfo=UTC),
          full_moon=dt.datetime(2026,12,24,1,28,tzinfo=UTC),last_quarter=dt.datetime(2026,12,30,18,59,tzinfo=UTC),new_moon_dec=dt.datetime(2026,12,9,0,52,tzinfo=UTC),new_moon_jan=dt.datetime(2027,1,7,20,24,tzinfo=UTC),full_moon_jan=dt.datetime(2027,1,22,12,17,tzinfo=UTC))
E=0.0167; YR=365.256; ADN=0.033
SITE=('Super-K (Kamioka)',36.43,137.31)
def flux(t): return 1+2*E*math.cos(2*math.pi*(t-USNO['perihelion_2027']).total_seconds/86400/365.256)
def sun_alt(t,lat,lon):
    d=(t-dt.datetime(2000,1,1,12,tzinfo=UTC)).total_seconds/86400
    L=math.radians((280.46+0.9856474*d)%360); gm=math.radians((357.528+0.9856003*d)%360)
    lam=L+math.radians(1.915)*math.sin(gm)+math.radians(0.02)*math.sin(2*gm); eps=math.radians(23.439)
    dec=math.asin(math.sin(eps)*math.sin(lam)); ra=math.atan2(math.cos(eps)*math.sin(lam),math.cos(lam))
    gmst=math.radians((280.46061837+360.98564736629*d)%360); ha=gmst+math.radians(lon)-ra
    la=math.radians(lat); return math.degrees(math.asin(math.sin(la)*math.sin(dec)+math.cos(la)*math.cos(dec)*math.cos(ha)))
def moon_illum(t):
    syn=29.530589; ph=((t-USNO['new_moon_dec']).total_seconds/86400/syn)%1; return (1-math.cos(2*math.pi*ph))/2, ph
CLASSES={'nu-flux (8B / ES)':['neutrino net/bait','pathway/Le Sage','neutrino-rejection','electron flow nu-e','capsule core','two-level eps','chips/qubits as sensors','stone chamber (solar part)','double helix (as detector)','shadow family (sterile admixture)'],
 'nu-flux (low E, no day/night)':['7Be/pp-type channels in the same branches'],
 'tide / lunar':['night/Moon','stones expose','history inputs (tide on blocks)','mist in the wind (gravimeter readout)'],
 'light / moonlight / anti-daylight':['anti-phase / anti-light','oddity light channel','electron clouds (optical readout)'],
 'sidereal / rotation':['handedness frame','hemispheres','mist / DM wind direction'],
 'timing-neutral (cosmological or geometric)':['dark energy / stretch','jets','geon','scale mirror','three-scale']}
def score(cls,t):
    alt=sun_alt(t,SITE[1],SITE[2]); night=alt<0; il,ph=moon_illum(t)
    if cls=='nu-flux (8B / ES)': return flux(t)*(1+ADN/2 if night else 1-ADN/2),dict(alt=alt)
    if cls=='nu-flux (low E, no day/night)': return flux(t),dict(alt=alt)
    if cls=='tide / lunar':
        return 1+0.46*math.cos(4*math.pi*ph),dict(phase=ph)   # spring/neap ratio of the lunar+solar tide (~1.46 / 0.54 amplitude; order)
    if cls=='light / moonlight / anti-daylight': return (il if night else 0.0),dict(illum=il,night=night)
    return 1.0,{}
def windows:
    W=[('Dec 21 2026 solstice night (longest night, lowest Sun: deepest nadir paths)',dt.datetime(2026,12,21,10,0,tzinfo=UTC),dt.datetime(2026,12,21,22,0,tzinfo=UTC)),
       ('Dec 23-24 full moon night',dt.datetime(2026,12,23,8,0,tzinfo=UTC),dt.datetime(2026,12,24,20,0,tzinfo=UTC)),
       ('New Year nights Dec 31 2026 - Jan 3 2027',dt.datetime(2026,12,31,0,0,tzinfo=UTC),dt.datetime(2027,1,4,0,0,tzinfo=UTC)),
       ('perihelion Jan 3 2027 02:33 UTC +/- 12 h',dt.datetime(2027,1,2,14,33,tzinfo=UTC),dt.datetime(2027,1,3,14,33,tzinfo=UTC)),
       ('Jan 7 2027 new moon (darkest nights)',dt.datetime(2027,1,7,0,0,tzinfo=UTC),dt.datetime(2027,1,9,0,0,tzinfo=UTC)),
       ('Dec 9 2026 new moon',dt.datetime(2026,12,8,0,0,tzinfo=UTC),dt.datetime(2026,12,10,0,0,tzinfo=UTC)),
       ('reference: aphelion Jul 5 2027 (minimum flux)',dt.datetime(2027,7,4,17,0,tzinfo=UTC),dt.datetime(2027,7,5,17,0,tzinfo=UTC))]
    out={}
    for cls in CLASSES:
        rows=[]
        for n,a,b in W:
            hrs=[a+dt.timedelta(hours=h) for h in range(int((b-a).total_seconds//3600)+1)]
            sc=[score(cls,t)[0] for t in hrs]; nights=[t for t in hrs if sun_alt(t,SITE[1],SITE[2])<0]
            sn=[score(cls,t)[0] for t in nights] or [float('nan')]
            rows.append(dict(window=n,mean=g(float(np.mean(sc))),night_mean=g(float(np.nanmean(sn))),best_hour_UTC=hrs[int(np.argmax(sc))].isoformat,best_hour_PT=hrs[int(np.argmax(sc))].astimezone(PST).strftime('%a %b %d %Y %I:%M %p PST')))
        key='night_mean'
        rk=sorted(rows,key=lambda r:-(r[key] if r[key]==r[key] else -1))
        if cls=='light / moonlight / anti-daylight':
            out[cls]=dict(moonlight_rank=[r['window'] for r in rk],anti_daylight_dark_rank=[r['window'] for r in sorted(rows,key=lambda r:(r[key] if r[key]==r[key] else 9))],rows=rows)
        else: out[cls]=dict(rank=[r['window'] for r in rk],rows=rows,spread_best_over_worst=g(max(r[key] for r in rows if r[key]==r[key])/min(r[key] for r in rows if r[key]==r[key])))
    return out
def hourly:
    t0=dt.datetime(2026,12,1,tzinfo=UTC); hrs=[t0+dt.timedelta(hours=h) for h in range(62*24)]
    out={}
    for cls in CLASSES:
        sc=np.array([score(cls,t)[0] for t in hrs]); i=int(np.argmax(sc))
        out[cls]=dict(best_UTC=hrs[i].isoformat,best_PT=hrs[i].astimezone(PST).strftime('%a %b %d %Y %I:%M %p PST'),best=g(float(sc[i])),mean=g(float(sc.mean)),worst=g(float(sc.min)))
    rng=np.random.default_rng(4615); N=len(hrs)*len(CLASSES)*4; zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2); z=rng.normal(0,1,N)
    return dict(span='Dec 1 2026 - Jan 31 2027 hourly at Super-K latitude/longitude',per_class=out,lee=dict(trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((np.abs(z)>zthr).sum),note='simulated residuals after the known timing model; no hidden signal'))
if __name__=='__main__':
    def build: return dict(what='- TIMING AXIS on every hidden-sector branch (the-OPEN)',the=['"" (double helix)','""','""'],
        verified_USNO=dict(solstice_2026='Dec 21 2026 20:50 UTC =  (matches the earlier figure)',perihelion_2027='Jan 3 2027 02:33 UTC = Sat Jan 2 2027  (New Year window)',aphelion_2027='Jul 5 2027 05:06 UTC',moon=dict(full='Dec 24 2026 01:28 UTC ()',last_quarter='Dec 30 2026 18:59 UTC',new='Dec 9 2026 00:52 UTC; Jan 7 2027 20:24 UTC'),source='aa.usno.navy.mil/api/seasons?year=2026,2027 and /api/moon/phases'),
        public_inputs=dict(annual_flux='+/-3.34% (e = 0.0167), max at perihelion',day_night='Super-K A_DN = -3.3% (night higher) for 8B ES; ~0 for 7Be (Borexino)',winter_core_paths='at 36 N in late December the midnight Sun sits ~77 deg below the horizon: night paths cross the mantle and core (core needs nadir < ~33 deg) - December nights are the core-crossing season for northern sites'),
        classes=CLASSES,window_ranking=windows,hourly_sweep=hourly,
        honest='timing changes known-physics signal by a few % (nu flux: best/worst ~1.10 incl. day/night), by ~2.7x for tides (spring/neap), and 0 -> full for moonlight. These are known modulations; a hidden effect must exceed them under the trials factor. Timing is a swept input on paper; real-world tests are outside "maxed".',tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'TIMING-.json',a)
    for k,v in a['window_ranking'].items: print(k,'|',(v.get('rank') or v.get('moonlight_rank'))[:2],v.get('spread_best_over_worst'))
    for k,v in a['hourly_sweep']['per_class'].items: print(k,v['best_PT'],v['best'])
    print(a['pass2'],a['hourly_sweep']['lee'])
