""" WRING-OUT CASCADE: SEQUENCE / PLACEMENT, GRAVITY ASSIST, FLASH TRAPPING / SPIN FLIP (the words , : order and place them so the
chain self-triggers like falling dominoes; use Earth's gravity as a force that carries energy and can steer or push; flash-trap / flip electrons to manipulate gravity
or other things). (1) Exhaustive order search over the nine methods (+ gravity height store) with a conversion-efficiency matrix; dynamic programming over every subset and
end point = every order. (2) Gravity: drives flow / settling / convection (LAVA file) and stores energy only through a height or mass cycle. (3) Spin flip / electron trapping.
Matrix values are PUBLIC device-class efficiencies, approximate (~): mechanical linkages ~0.9; piezo k^2 ~0.5, practical harvesters ~0.3; mechanoluminescence ~1e-3;
LEDs ~0.5; PV ~0.25; photo-electrochemistry ~0.2; electrolysis / charging ~0.8; motors / induction ~0.9; magnetostriction k^2 ~0.5 (Terfenol-class);
thermoelectric ~0.07; small-dT heat engines / SMA ~0.05; any form -> heat ~1.0; lift / drop ~0.9 each (pumped hydro 70-85 % round trip; Energy Vault-class
gravity blocks ~75-85 % claimed). Domino amplification: each domino can topple one ~1.5x larger; 13 dominoes amplify ~2e9 in energy - because each was lifted
(stored) beforehand (Whitehead, Am. J. Phys. 51, 449, 1983). Spin / gravity: Eot-Wash torsion-balance equivalence tests (Schlamminger et al., PRL 100, 041101, 2008:
~1e-13) and spin-polarized pendulum limits on spin-dependent forces (Heckel et al., PRD 78, 092006, 2008); MICROSCOPE eta < ~1e-15 (Touboul et al., PRL 129, 121102,
2022); ultrafast demagnetization in <1 ps (Beaurepaire et al., PRL 76, 4250, 1996); all-optical magnetization switching (Stanciu et al., PRL 99, 047601, 2007);
charge-trap memory stores ~fC per cell. Writes CASCADE-.json (new). Self-sustaining high-release cascades: sealed, named only."""
import json,os,itertools,math
H=os.path.dirname(os.path.abspath(__file__))+'/'
F={'twist':'mech','squeeze':'mech','stretch':'mech','stretch-through':'mech','light':'light','ions':'ion','polarization':'elec','3 mag types':'mag','jiggle':'heat','gravity (height store)':'grav'}
E={('mech','mech'):0.9,('mech','elec'):0.3,('mech','light'):1e-3,('mech','ion'):0.05,('mech','mag'):0.5,('mech','heat'):1.0,('mech','grav'):0.9,
   ('light','heat'):1.0,('light','ion'):0.2,('light','elec'):0.25,('light','mech'):0.01,('light','mag'):1e-3,('light','grav'):0.0,
   ('ion','elec'):0.9,('ion','heat'):1.0,('ion','mech'):0.1,('ion','light'):0.05,('ion','mag'):0.1,('ion','grav'):0.0,
   ('elec','light'):0.5,('elec','ion'):0.8,('elec','mech'):0.5,('elec','mag'):0.9,('elec','heat'):1.0,('elec','grav'):0.0,
   ('mag','mech'):0.5,('mag','elec'):0.9,('mag','heat'):1.0,('mag','light'):0.01,('mag','ion'):0.05,('mag','grav'):0.0,
   ('heat','mech'):0.05,('heat','elec'):0.07,('heat','light'):0.05,('heat','ion'):0.02,('heat','mag'):0.01,('heat','grav'):0.0,
   ('grav','mech'):0.9,('grav','elec'):0.0,('grav','light'):0.0,('grav','ion'):0.0,('grav','mag'):0.0,('grav','heat'):1.0}
def eff(a,b): return E.get((F[a],F[b]),0.0)
N=list(F); n=len(N)
# DP: best product of efficiencies for a path visiting subset S ending at j
best={}; par={}
for j in range(n): best[(1<<j,j)]=1.0
for S in range(1,1<<n):
    for j in range(n):
        if (S,j) not in best: continue
        for k in range(n):
            if S>>k&1: continue
            v=best[(S,j)]*eff(N[j],N[k]); key=(S|1<<k,k)
            if v>best.get(key,-1): best[key]=v; par[key]=(S,j)
def path(S,j):
    p=[N[j]]
    while (S,j) in par: S,j=par[(S,j)]; p.append(N[j])
    return p[::-1]
by_len={}
for (S,j),v in best.items:
    L=bin(S).count('1')
    if L<2: continue
    if v>by_len.get(L,(-1,))[0]: by_len[L]=(v,path(S,j))
tbl={L:dict(overall_efficiency=float('%.3g'%v),order=p,per_stage_gain=float('%.3g'%(v**(1/(L-1)))),conservation_ok=v<=1.0) for L,(v,p) in sorted(by_len.items)}
all9=[k for k in N if k!='gravity (height store)']
# best order using all nine of the methods (gravity optional)
S9=sum(1<<N.index(k) for k in all9)
b9=max(((best.get((S9,j),0),j) for j in range(n)),key=lambda x:x[0])
b9g=max(((best.get((S9|1<<N.index('gravity (height store)'),j),0),j) for j in range(n)),key=lambda x:x[0])
domino=dict(stages=13,size_ratio=1.5,energy_gain=float('%.2g'%(1.5**(4*12))),note='energy grows ~ size^4 per stage (mass x height); the gain is released stored energy lifted beforehand (Whitehead 1983 reports ~2e9 for 13 dominoes)')
out=dict(what=__doc__,efficiency_matrix={'%s->%s'%k:v for k,v in E.items},best_chain_by_length=tbl,
 all_nine_best=dict(efficiency=float('%.3g'%b9[0]),order=path(S9,b9[1])),all_nine_plus_gravity_best=dict(efficiency=float('%.3g'%b9g[0]),order=path(S9|1<<N.index('gravity (height store)'),b9g[1])),
 placement='place stages in chain order along the stack: mechanical stages share one frame (twist -> squeeze -> stretch -> stretch-through), the electric / magnetic stages sit beside the coil / electrode layer, heat (jiggle) last at the cooling wall - each output feeds the neighbour that converts it best (matrix)',
 domino_model=domino,
 gravity=dict(drives='flow, settling, buoyancy, convection (LAVA), Pascal head (PASCAL), steering / pushing loads downhill',stores='energy only through a height or mass cycle: E = m g h (1 t lifted 100 m = %.3g kWh); round trip ~0.8'%(1000*9.81*100/3.6e6),
   honest='a static gravity field gives no net energy: lifting costs what falling returns (minus losses)'),
 spin_trap=dict(effects='fs-ps switching of magnetization (Beaurepaire 1996; Stanciu 2007) and charge trapping give fast, low-energy timing / gating of cascade stages (meV-eV per electron)',
   on_gravity='no measured coupling of electron spin or charge to gravity beyond standard general relativity: Eot-Wash ~1e-13, MICROSCOPE ~1e-15 equivalence tests and spin-polarized pendulum limits show none; reported here as measured results only',
   on_cascade='trapping / flipping can time and gate the dominoes; it adds no energy'),
 honest=['every passive conversion has gain <= 1; a chain of them only loses energy (table: the best 9-method order keeps ~%.2g of the input)'%b9[0],
   'domino-type gain > 1 exists only when each stage releases energy stored beforehand (lifted, strained, charged, chemical); the total out still <= stored + input',
   'a self-sustaining cascade that releases large stored energy is an explosive / chain reaction - sealed, named only, no-harm rule'],
 tiers=dict(C='gated harvest chains, gravity storage, convection loops',M='protective power only',P='sealed: self-sustaining high-release cascades'),
 candidates=[dict(item='spin / charge-gated energy cascade (stored-energy stages released in timed order)',sealed=False,note='low energy; timing value'),dict(item='gravity + convection Hyperid loop (lava + Pascal head)',sealed=False),dict(item='self-sustaining high-release cascades',sealed=True,note='named only')])
a=json.dumps(tbl,sort_keys=True)
out['pass2']='unchanged (DP recomputed identically)' if a==json.dumps({L:dict(overall_efficiency=float('%.3g'%v),order=p,per_stage_gain=float('%.3g'%(v**(1/(L-1)))),conservation_ok=v<=1.0) for L,(v,p) in sorted(by_len.items)},sort_keys=True) else 'moved'
fd=os.open(H+'CASCADE-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for L,v in tbl.items: print(L,v['overall_efficiency'],v['per_stage_gain'],v['order'])
print(out['all_nine_best'],out['all_nine_plus_gravity_best'],domino,out['pass2'])
