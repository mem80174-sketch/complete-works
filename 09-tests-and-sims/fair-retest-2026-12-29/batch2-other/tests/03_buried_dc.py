
import json, math
def psat(T): return 0.61094*math.exp(17.625*T/(T+243.04))
def w(T,rh=1.0,P=101.325):
    pv=rh*psat(T); return 0.622*pv/(P-pv)
F=lambda f:(f-32)/1.8
mean=[F(x) for x in [56.8,59.9,66.3,73.2,82.0,91.4,95.5,94.4,89.2,77.4,65.1,55.8]]
low=[F(x) for x in [46.0,49.0,54.5,60.8,69.5,78.6,84.5,83.6,78.1,65.6,53.7,45.3]]
dew=[F(x) for x in [32.4,32.2,32.9,31.6,34.3,39.0,56.1,58.3,52.3,43.0,35.8,33.1]]
days=[31,28,31,30,31,30,31,31,30,31,30,31]
o={'validation_psat30':psat(30),'err30_pct':100*(psat(30)/4.247-1),'validation_psat35':psat(35),'err35_pct':100*(psat(35)/5.629-1)}
k=1.741; z=1.5; Tb=30; Te=35; P=100e6; L=2.43e6
we=w(Te); wb=w(Tb)
rows=[]
for A,name in [(1e5,'hall_footprint'),(1.1e6,'1.1km2')]:
    tot=0
    for i in range(12):
        wi=w(dew[i])
        dl=max(0,min(1,(we-wb)/(we-wi)))
        q=max(0,k*(Tb-mean[i])/z)
        cap=min(dl,q*A/P)
        tot+=cap*days[i]
        if name=='hall_footprint': rows.append([i+1,round(mean[i],1),round(q,1),round(dl,3),round(cap,4)])
    o['annual_capture_'+name]=tot/365
    o['net_WUE_'+name]=2.2*(1-tot/365)
o['monthly_hall [month,meanC,W/m2,dewlimit,capture]']=rows
o['peak_flux_W_m2']=max(r[2] for r in rows)
o['months_zero_soil_rejection']=sum(1 for r in rows if r[2]==0)
o['months_night_low_above_25C']=sum(1 for x in low if x>25)
o['july_low_C']=low[6]
# night coil 10 MW: equivalent to using a 10 MW dry cooler directly
o['net_WUE_with_10MW_night_coil']=2.2*(0.9-o['annual_capture_hall_footprint'])
o['net_WUE_baseline_tower_plus_same_10MW_dry']=2.2*0.9
o['baseline_liquid_dry_WUE']=0.0
# area needed for 10%
avgq=sum(max(0,k*(Tb-m)/z)*d for m,d in zip(mean,days))/365
o['avg_flux_W_m2']=avgq
o['area_km2_for_10pct']=0.1*P/avgq/1e6
o['hall_heat_density_W_m2']=P/1e5
o['soil_share_of_hall_heat']=avgq/(P/1e5)
# water store: 10 MW for a day, store must be re-cooled
o['store_m3_per_day_10MW_10K']=10e6*86400/(4186*10)/1000
# captured water per day
o['captured_m3_day_hall']=2.2*100e3*24/1000*o['annual_capture_hall_footprint']
o['evaporated_m3_day']=2.2*100e3*24/1000
# roof load of 2 m soil
o['cover_load_kPa_2m_1800kgm3']=2*1800*9.81/1000
print(json.dumps(o,indent=1))
