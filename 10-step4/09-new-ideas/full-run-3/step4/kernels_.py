""" family kernels: first-order PUBLIC physics, worst/mid/best. Generic pointers per formula family.
They are NOT item-specific designs and NOT the numbers; every input is a labelled public/assumed range.
No over-unity: every efficiency <= 1, E_out <= E_in, recapture <= unused return."""
import math
g=9.81; RHO_W=1025.0; SIGMA=5.670e-8
def W(w,m,b,unit,verdict,note='',better='higher'):
    return {'worst':w,'mid':m,'best':b,'unit':unit,'verdict':verdict,'note':note,'better':better}
def r(x,n=3):
    if isinstance(x,(int,float)):
        if x==0: return 0
        return round(x, max(0, n-1-int(math.floor(math.log10(abs(x))))))
    return x
def heat_balance(UA_dT=((50,10),(200,20),(500,40))):
    q=[u*d for u,d in UA_dT]
    return W(r(q[0]),r(q[1]),r(q[2]),'W moved per unit (Q = U A dT; U A in W/K, dT in K; public ranges)','PASS as a sizing rule; real U needs bench','U A and dT are public example ranges')
def carnot(Th=(330,400,850),Tc=(300,300,300),frac=(0.3,0.45,0.6)):
    e=[f*(1-c/h) for h,c,f in zip(Th,Tc,frac)]
    return W(r(e[0]),r(e[1]),r(e[2]),'share of heat turned to work (fraction of Carnot x Carnot)','PARTIAL: low-grade heat gives little work; recapture <= unused return','Th from chip-warm to engine exhaust; second-law fraction public 0.3-0.6')
def mass_flow(eff=(0.7,0.85,0.95)):
    return W(eff[0],eff[1],eff[2],'share of input mass/flow delivered (balance closes; rest is loss/leak)','PASS: balance closes, nothing created')
def capture_clog(cap=(0.5,0.8,0.95),clog_per_month=(0.3,0.1,0.02)):
    v=[c*(1-k) for c,k in zip(cap,clog_per_month)]
    return W(r(v[0]),r(v[1]),r(v[2]),'net capture after one month of clogging/fouling (capture x (1-decay))','PARTIAL: cleaning interval sets real value','public filter/fouling ranges')
def space_rad(eps=(0.3,0.8,0.9),alpha=(0.9,0.3,0.2),S=1361):
    T=[(a*S/(4*e*SIGMA))**0.25 for a,e in zip(alpha,eps)]
    return W(r(T[0]),r(T[1]),r(T[2]),'K equilibrium temperature of a sunlit body (alpha S = 4 eps sigma T^4) SPACE ONLY','PASS with coatings; space only, never used for water',better='lower')
def prop_screen:
    return W('rank only','rank only','rank only','property screen (strength, conductivity, density, cost) vs role','PASS as a ranking tool; picks need bench data','no numbers invented',better='label')
def energy_budget(stages=((0.6,0.7,0.8),(0.85,0.92,0.97),(0.85,0.92,0.97))):
    e=[1.0,1.0,1.0]
    for s in stages:
        e=[x*y for x,y in zip(e,s)]
    return W(r(e[0]),r(e[1]),r(e[2]),'E_out / E_in through 3 stages (conversion x transfer x storage)','PASS: always < 1, no over-unity')
def store_roundtrip(rt=(0.7,0.85,0.95)):
    return W(rt[0],rt[1],rt[2],'store round-trip efficiency (public battery/thermal ranges)','PASS: losses counted')
def detect_snr(snr_db=(3,10,20)):
    # Gaussian detection with threshold at SNR/2 (equal error), Pd = Q(-d/2)
    pd=[0.5*math.erfc(-(10**(s/20))/2/math.sqrt(2)) for s in snr_db]
    return W(r(pd[0]),r(pd[1]),r(pd[2],4),'detection probability at equal-error threshold vs SNR (3/10/20 dB)','PASS at >=10 dB; FAIL near 3 dB')
def averaging(N=(4,16,100)):
    return W(r(math.sqrt(N[0])),r(math.sqrt(N[1])),r(math.sqrt(N[2])),'SNR gain sqrt(N) at N times the time or parts','PASS, costs time/parts')
def stress(F_A_MPa=(400,150,50),yield_MPa=250):
    sf=[yield_MPa/x for x in F_A_MPa]
    return W(r(sf[0]),r(sf[1]),r(sf[2]),'safety factor yield/(F/A) for mild-steel-class part','FAIL worst (<1) ; PASS mid/best','public steel yield 250 MPa; loads assumed')
def optical_loss(N=(10,5,3),R=(0.04,0.01,0.0025)):
    T=[(1-x)**(2*n) for n,x in zip(N,R)]
    return W(r(T[0]),r(T[1]),r(T[2]),'transmission through N two-face elements','PASS with AR coatings')
def abcd(bounces=(20,8,3),loss=(0.02,0.01,0.002)):
    T=[(1-l)**b for b,l in zip(bounces,loss)]
    return W(r(T[0]),r(T[1]),r(T[2]),'power left after bounce path (ABCD geometry fixes hits; loss per bounce public)','PASS for short bounce counts')
def layered_escape(catch=((0.5,0.5),(0.8,0.8,0.8),(0.9,0.95,0.95,0.99))):
    e=[math.prod(1-c for c in cs) for cs in catch]
    return W(r(e[0]),r(e[1]),r(e[2]),'escape probability through independent layers = product(1-catch)','PASS; independence is an assumption (red-team needed)',better='lower')
def redteam(adapt=(0.5,0.2,0.05),base=(0.25,0.008,2.5e-6)):
    e=[min(1,b*(1+a*10)) for a,b in zip(adapt,base)]
    return W(r(e[0]),r(e[1]),r(e[2]),'escape after adaptive attacker (layer escape x (1+10 x adaptation))','PARTIAL: adaptation erodes layered gains; real red-team needed',better='lower')
def throughput(util=(0.5,0.75,0.9)):
    return W(util[0],util[1],util[2],'delivered share of peak throughput (utilization)','PASS; utilization cannot exceed 1')
def roofline(AI=(0.5,4,32),peak_TF=100,BW_TBs=4):
    p=[min(peak_TF,BW_TBs*a)/peak_TF for a in AI]
    return W(r(p[0]),r(p[1]),r(p[2]),'share of peak compute reachable (roofline min(peak, BW x arithmetic intensity))','PARTIAL: low-intensity work is bandwidth bound','public example 100 TF / 4 TB/s')
def queue(load=(0.95,0.85,0.6)):
    w=[1/(1-x) for x in load]
    return W(r(w[0]),r(w[1]),r(w[2]),'mean wait / service time (M/M/1, 1/(1-rho))','PASS below ~85% load; FAIL near saturation',better='lower')
def thickness(t_mm=(5,1,0.1),k=(1,10,100)):
    R=[(t*1e-3)/kk for t,kk in zip(t_mm,k)]
    return W(r(R[0]),r(R[1]),r(R[2]),'m2K/W conduction resistance per area (t/k)','PASS: thinner / higher-k layer lowers resistance',better='lower')
def field_force(B=(0.1,0.5,1.5)):
    p=[b*b/(2*4e-7*math.pi) for b in B]
    return W(r(p[0]),r(p[1]),r(p[2]),'Pa magnetic pressure B^2/(2 mu0) available to push/hold','PASS as a force budget; power to hold counted separately')
def ion_transport(sigma=(0.01,1,5),E=(10,100,1000)):
    j=[s*e for s,e in zip(sigma,E)]
    return W(r(j[0]),r(j[1]),r(j[2]),'A/m2 current density j = sigma E (seawater sigma ~5 S/m public)','PASS as a transport scale; electrode losses extra')
def drag_power(rho=1025,Cd=(1.0,0.3,0.1),A=1.0,v=(5,5,5)):
    P=[0.5*rho*c*A*x**3 for c,x in zip(Cd,v)]
    return W(r(P[0]),r(P[1]),r(P[2]),'W per m2 frontal area at 5 m/s in water (0.5 rho Cd A v^3)','PASS: shape (Cd) dominates',better='lower')
def process_yield(y=(0.6,0.85,0.97),steps=10):
    Y=[x**(1) for x in y]
    return W(r(Y[0]),r(Y[1]),r(Y[2]),'per-process yield (public fab/assembly ranges)','PARTIAL: yield is bench-set')
KERNELS=[('heat balance',heat_balance),('heat-to-work <= Carnot',carnot),('mass / flow balance',mass_flow),('capture vs clog',capture_clog),
 ('space only',space_rad),('property screen',prop_screen),('energy budget',energy_budget),('store round-trip',store_roundtrip),
 ('detection probability',detect_snr),('averaging gain',averaging),('load / stress',stress),('optical loss chain',optical_loss),
 ('bounce geometry',abcd),('layered escape',layered_escape),('red-team',redteam),('throughput / latency',throughput),
 ('memory-bandwidth roofline',roofline),('flow / queue',queue),('thickness scaling',thickness),('field forces',field_force),
 ('charge/ion transport',ion_transport),('power = drag x speed',drag_power),('process rate and yield',process_yield)]
def run_item(function_text):
    out={}
    t=function_text
    for key,f in KERNELS:
        k0=key.split(' ')[0] if key!='heat-to-work <= Carnot' else 'Carnot'
        if key in t or (key=='heat-to-work <= Carnot' and 'Carnot' in t) or (key=='space only' and 'space only' in t) or (key=='heat balance' and 'heat balance' in t):
            out[key]=f
    if 'dedicated first-order model' in t:
        out['energy budget']=energy_budget; out['store round-trip']=store_roundtrip; out['flow / queue']=queue
        out['_general_note']='general family: generic sanity kernels only; an item-specific model stays needs_sim'
    return out
