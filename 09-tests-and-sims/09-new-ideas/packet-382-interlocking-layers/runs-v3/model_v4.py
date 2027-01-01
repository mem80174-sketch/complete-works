
# #382 v4 modeled gap ranges. MODELED/ASSUMED, not measured. Nothing built.
# Relations (textbook): Arrhenius D = D0 exp(-Q/RT); diffusion length x ~ sqrt(D t) (order of magnitude);
# continuous cooling at rate R through a window: x^2 = integral D(T) dT / R   (effective time t = integral dT/R weighted by D).
import math, json
Rg = 8.314462618
def D(D0,Q,TC): return D0*math.exp(-Q/(Rg*(TC+273.15)))
def x2(D0,Q,Thi,Tlo,R,n=4000):  # R in C/s ; returns m^2
    h=(Thi-Tlo)/n; s=0.0
    for i in range(n):
        T=Tlo+(i+0.5)*h; s+=D(D0,Q,T)*h
    return s/R
out={}
# ---------- Fe-Ni ----------
# D proxy: Fe self-diffusion in gamma-Fe D0=5e-5 m2/s, Q=284 kJ/mol (Callister Table 5.2 via Smithells; fitted 900-1100 C; EXTRAPOLATED to 450-700 C = ASSUMED)
# window: 700 -> 450 C (published, S1)
YR=31557600.0
rates_myr=[56,338,100,10000]   # C per million years (published: S3 56..338; S1 100..10000)
fe=[]
for rm in rates_myr:
    R=rm/(1e6*YR)
    x=math.sqrt(x2(5e-5,284000,700,450,R))
    fe.append(dict(rate_C_per_Myr=rm, half_width_mm=x*1e3, full_width_mm=2*x*1e3))
out['FeNi_meteorite_rates']=fe
furn=[]
for Rs,lab in [(1/60.0,'1 C/min'),(1/6.0,'10 C/min'),(1.0,'1 C/s'),(10.0,'10 C/s'),(100.0,'100 C/s')]:
    x=math.sqrt(x2(5e-5,284000,700,450,Rs))
    furn.append(dict(rate=lab,rate_C_per_s=Rs,half_width_um=x*1e6,full_width_um=2*x*1e6))
out['FeNi_furnace_rates']=furn
# scaling check: width ~ R^-1/2 ; ratio meteorite(56 C/Myr) to furnace 1 C/s
x_m=math.sqrt(x2(5e-5,284000,700,450,56/(1e6*YR))); x_f=math.sqrt(x2(5e-5,284000,700,450,1.0))
out['FeNi_ratio_56Myr_to_1Cs']=x_m/x_f
# sensitivity to Q +-5 % (spread noted in source)
sens=[]
for q in [284000*0.95,284000,284000*1.05]:
    sens.append(dict(Q_kJ=q/1000,half_width_mm_at_56=math.sqrt(x2(5e-5,q,700,450,56/(1e6*YR)))*1e3, half_width_um_at_1Cs=math.sqrt(x2(5e-5,q,700,450,1.0))*1e6))
out['FeNi_Q_sensitivity']=sens
# ---------- steel ----------
# D proxy: C in gamma-Fe D0=2.3e-5, Q=148 kJ/mol (Callister Table 5.2; fitted 900-1100 C; extrapolated to 650-850 = ASSUMED)
windows={'S13 isothermal temps 752->721':(752,721),'ASSUMED wide 850->650':(850,650)}
st={}
for wn,(hi,lo) in windows.items():
    rows=[]
    for R in [0.1,1.0,7.0,10.0,100.0]:
        x=math.sqrt(x2(2.3e-5,148000,hi,lo,R))
        rows.append(dict(R_C_per_s=R,half_thickness_um=x*1e6,thickness_um=2*x*1e6,spacing_um_if_2x_thickness=4*x*1e6))
    st[wn]=rows
out['steel']=st
# grain size: plate length limit d/2 vs plate length = AR x thickness (AR ASSUMED 5,10,20)
gs=[]
for wn in ['ASSUMED wide 850->650']:
    for R in [1.0,10.0]:
        hi,lo=windows[wn]; th=2*math.sqrt(x2(2.3e-5,148000,hi,lo,R))*1e6
        for d in [30,55,100]:
            for AR in [5,10,20]:
                gs.append(dict(R=R,thickness_um=th,grain_um=d,AR=AR,plate_len_um=AR*th,half_grain_um=d/2,spans_half_grain=AR*th>=d/2))
out['steel_grain_check']=gs
json.dump(out,open('model_v4_results.json','w'),indent=1)
print('FeNi meteorite (Fe self-diffusion proxy, 700->450 C):')
for r in fe: print(' ',r)
print('FeNi furnace:')
for r in furn: print(' ',r)
print('ratio x(56 C/Myr)/x(1 C/s) =',out['FeNi_ratio_56Myr_to_1Cs'])
for r in sens: print(' sens',r)
for k,v in st.items():
    print('steel window',k)
    for r in v: print(' ',r)
print('grain check (R=1,10 C/s; wide window):')
for r in gs: print(' ',r)
