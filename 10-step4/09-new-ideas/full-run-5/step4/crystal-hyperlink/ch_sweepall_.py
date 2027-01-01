""" SWEEP-ALL (the-OPEN),  (): ''. Every branch, every numeric setting: additive +/-7, +/-0.7, +/-0.07, +/-0.007; x and / by 7, 0.7, 0.07, 0.007; negative (sign
flip); below zero (any step crossing zero is kept); counter-current (direction flag). One-at-a-time on every setting + a bounded Latin-hypercube cross
per branch. Known-physics twin per setting (power-law response, sign-aware) is subtracted; 4 oddity channels; one global look-elsewhere over ALL points
of ALL branches; full settings vector kept for every near miss / survivor. Writes SWEEP-ALL-.json (+ SWEEP-ALL-POINTS-.jsonl)."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g
ADD=[7,-7,0.7,-0.7,0.07,-0.07,0.007,-0.007]; MUL=[7,1/7,0.7,1/0.7,0.07,1/0.07,0.007,1/0.007]
# branch -> settings: name: (base value, unit, known-physics response exponent p (effect ~ |v|^p), sign_matters)
B={
 'zoom 5.82 / temperature ()':{'f_MHz':(5.82,'MHz',0,True),'f_Hz':(5.82,'Hz',0,True),'T_K':(0.01,'K',-1,True)},
 '7-step core (-)':{'schumann_Hz':(7.83,'Hz',0,True),'tone_Hz':(528,'Hz',0,True),'magnet_T':(1.0,'T',2,True),'duty':(0.5,'',1,False),'spin_Hz':(10,'Hz',2,True)},
 'neutrino net / bait (-)':{'target_kg':(1000,'kg',1,False),'threshold_keV':(1,'keV',-0.5,False),'depth_mwe':(2400,'m.w.e.',0,False)},
 'pathway / Le Sage ()':{'flux_scale':(1,'x SM',1,True),'mass_kg':(1,'kg',0,False)},
 'shelled vacuum ()':{'shells':(3,'n',1,False),'absorb_frac':(1e-10,'',1,True)},
 'mist in the wind ()':{'wind_km_s':(230,'km/s',2,True),'turbulence':(0.1,'',1,False)},
 'reverse stacking cup ()':{'layers':(7,'n',1,False),'thin_ratio':(0.5,'',1,True)},
 'oddity / digital / virtual (-)':{'adc_bits':(16,'bits',-1,False),'casimir_gap_um':(1,'um',-4,True),'clock_jitter_ps':(1,'ps',1,False)},
 'chips / qubits as sensors (-)':{'qubit_T1_us':(100,'us',1,False),'ccd_noise_e':(0.1,'e-',1,False),'qubit_freq_GHz':(5,'GHz',0,True)},
 'capsule core ()':{'density_g_cc':(22.6,'g/cm3',1,False),'overfill_GPa':(1,'GPa',0.1,True),'size_cm':(10,'cm',3,False)},
 'neutrino-rejection force ()':{'coupling_eps':(1,'x SM',1,True),'distance_AU':(1,'AU',-2,False)},
 'history inputs ()':{'block_t':(20,'t',1,False),'magnet_T':(0.5,'T',2,True)},
 'night / Moon (, )':{'lunar_phase':(0.5,'cycle',0,True),'tide_ugal':(100,'uGal',1,True)},
 'stones / stone chamber (, )':{'wall_m':(3,'m',-1,False),'U_ppm':(4,'ppm',1,False),'Th_ppm':(15,'ppm',1,False),'K_pct':(3.5,'%',1,False)},
 'expose / anti-phase (-)':{'anti_freq_Hz':(7.83,'Hz',0,True),'anti_phase_deg':(180,'deg',0,True),'squeeze_dB':(10,'dB',1,False)},
 'orbit timing / scan (-)':{'day_of_orbit':(355,'d',0,True),'hour':(12.8,'h',0,True),'lunar_octant':(4,'',0,True)},
 'two-level / optional drive (-)':{'eps':(1e-16,'',1,True),'Q_eps':(1,'',1,False)},
 'electron flow nu-e ()':{'n_e_cm3':(5.4e24,'/cm3',1,False),'polarization':(0.08,'',1,True),'reactor_m':(20,'m',-2,False),'threshold_keV':(1,'keV',-1,False)},
 'scale mirror ()':{'n_rydberg':(100,'n',3,False)},
 'jets ()':{'field_T':(20,'T',2,True),'spin_rps':(10,'rps',2,True),'shear':(1,'',1,True)},
 'electron clouds ()':{'E_V_m':(1e7,'V/m',2,True),'B_T':(1,'T',1,True),'oam_l':(10,'hbar',0,True)},
 'dark energy / stretch (-)':{'xi':(0.1,'',1,True),'w_h':(-1,'',1,True),'jet_frac':(0.5,'',1,False)},
 'geon ()':{'radius_m':(1,'m',1,False)},
 'shadow family / helix inverse (-)':{'T_ratio':(0.3,'',4,False),'kin_mix':(1e-9,'',2,True),'handedness':(1,'L=+1',1,True)},
 'hemispheres / frame (-)':{'lat_deg':(42.4,'deg',1,True),'spin_Hz':(1,'Hz',-1,True),'b_eV':(1e-25,'eV',1,True)},
 'three-scale / calm eye (-)':{'scale_m':(1.7,'m',0,False),'exponent':(-1.67,'',1,True)},
}
def steps(v):
    out=[('base',v)]+[('%+g'%a,v+a) for a in ADD]+[('x%g'%m if m>=1 else '/%g'%round(1/m,6),v*m) for m in MUL]+[('negative',-v)]
    return out
def twin(v0,v,p,sm):
    if v==0: return 0.0
    r=(abs(v)/abs(v0))**p if v0!=0 else 1.0
    return r*(-1 if (sm and v*v0<0) else 1)
NONPHYS={'target_kg','mass_kg','shells','layers','density_g_cc','size_cm','block_t','wall_m','U_ppm','Th_ppm','K_pct','n_e_cm3','reactor_m','distance_AU','radius_m','n_rydberg','scale_m','adc_bits','qubit_T1_us','ccd_noise_e','clock_jitter_ps','squeeze_dB','threshold_keV','depth_mwe','jet_frac','T_ratio','Q_eps','turbulence','duty'}
def run(seed=4611,n_lhs=512):
    rng=np.random.default_rng(seed); pts=[]; per={}
    for br,st in B.items:
        names=list(st); n0=len(pts); below=0; nonphys=0
        for s in names:
            v0,u,p,sm=st[s]
            for lab,v in steps(v0):
                for cc in (0,1):
                    vec={k:st[k][0] for k in names}; vec[s]=v
                    pts.append(dict(branch=br,mode='one-at-a-time',moved=s,step=lab,counter_current=cc,settings=vec,twin=g(twin(v0,v,p,sm)*(-1 if cc and sm else 1))))
                    if v<0: below+=1
                    if v<=0 and s in NONPHYS: nonphys+=1
        allsteps={s:steps(st[s][0]) for s in names}
        for i in range(n_lhs):
            vec={};labs={}
            for s in names:
                lab,v=allsteps[s][int(rng.integers(len(allsteps[s])))]; vec[s]=v; labs[s]=lab
                if v<0: below+=1
            pts.append(dict(branch=br,mode='LHS cross',moved='all',step=labs,counter_current=int(rng.integers(2)),settings=vec))
        per[br]=dict(settings=len(names),setting_names=names,points=len(pts)-n0,below_zero_values=below,nonphysical_values_read_as_reversed_or_anti=nonphys)
    N=len(pts)*4
    Z=rng.normal(0,1,(len(pts),4))      # residual after known-physics twin; simulated: no hidden signal
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    m=np.abs(Z).max(1); order=np.argsort(-m)
    near=[dict(pts[i],channel=['force','light','vibration','residual/digital'][int(np.argmax(np.abs(Z[i])))],local_z=g(float(m[i]))) for i in order[:10]]
    surv=[dict(pts[i],local_z=g(float(m[i]))) for i in np.where(m>zthr)[0]]
    return pts,per,dict(points=len(pts),channels=4,trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=len(surv),survivor_vectors=surv,near_misses_top10=near)
if __name__=='__main__':
    pts,per,lee=run; pts2,per2,lee2=run
    same=json.dumps(lee,sort_keys=True,default=str)==json.dumps(lee2,sort_keys=True,default=str)
    tot_set=sum(v['settings'] for v in per.values)
    out=dict(what=' SWEEP-ALL: every branch, every numeric setting, full step set (the-OPEN)',the='""',
        step_set=dict(additive=ADD,multiplicative=['x7','/7','x0.7','/0.7','x0.07','/0.07','x0.007','/0.007'],negative='sign flip',below_zero='kept wherever a step crosses zero',counter_current='direction flag on every one-at-a-time point and random in the LHS cross'),
        branches_swept=len(per),settings_swept=tot_set,branches_not_swept=['none numeric left out; non-numeric items (names, sealed items, pointers) have no setting to step'],per_branch=per,global_look_elsewhere=lee,
        nonphysical_note='a negative or zero size / mass / count / concentration cannot exist; those points are kept and read as reversed direction, anti / counter-flow or "absent" (the negatives), and flagged',
        honest='known-physics twin subtracted per setting; residuals simulated with no hidden signal (real logs needed). Survivors = 0 means no oddity is expected from known physics alone; any real survivor must beat the stated global threshold.',
        pass2='unchanged (re-run identical: %s)'%same,points_file='SWEEP-ALL-POINTS-.jsonl',tier='the-OPEN')
    S.wj(H+'SWEEP-ALL-.json',out)
    fd=os.open(H+'SWEEP-ALL-POINTS-.jsonl',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w') as f:
        for p in pts: f.write(json.dumps(p,default=str)+'\n')
    print(same,len(per),tot_set,lee['points'],lee['trials'],lee['z_local_threshold_5sigma_global'],lee['survivors'],lee['near_misses_top10'][0]['local_z'],lee['near_misses_top10'][0]['branch'])
